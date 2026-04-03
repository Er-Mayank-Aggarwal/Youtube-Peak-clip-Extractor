import requests
import re
import json
import numpy as np
from scipy.signal import find_peaks


# -------------------------------
# STEP 1: Extract heatmap / markers
# -------------------------------
def extract_heatmap(video_url):
    headers = {"User-Agent": "Mozilla/5.0"}
    html = requests.get(video_url, headers=headers).text

    # Extract ytInitialData
    match = re.search(r"var ytInitialData = ({.*?});", html)
    if not match:
        raise Exception("ytInitialData not found")

    data = json.loads(match.group(1))
    json.dump(data, open("debug_ytInitialData.json", "w"), indent=2)  # Save for debugging
    # Recursive search for markers
    def find_markers(obj):
        if isinstance(obj, dict):
            # Case 1: New format
            if "markers" in obj and isinstance(obj["markers"], list):
                if len(obj["markers"]) > 0 and "intensityScoreNormalized" in obj["markers"][0]:
                    return obj["markers"]

            # Case 2: Old format
            if "heatMarkers" in obj:
                return obj["heatMarkers"]

            for v in obj.values():
                result = find_markers(v)
                if result:
                    return result

        elif isinstance(obj, list):
            for item in obj:
                result = find_markers(item)
                if result:
                    return result

        return None

    markers = find_markers(data)

    if not markers:
        raise Exception("No heatmap data found for this video")

    return markers


# -------------------------------
# STEP 2: Build engagement timeline
# -------------------------------
def build_timeline(markers):
    timeline = {}

    for m in markers:
        # Handle both formats safely
        start = int(m.get("startMillis", m.get("timeRangeStartMillis", 0))) // 1000
        duration = int(m.get("durationMillis", m.get("markerDurationMillis", 0))) // 1000
        score = m.get("intensityScoreNormalized", m.get("heatMarkerIntensityScoreNormalized", 0))

        for t in range(start, start + duration):
            timeline[t] = score

    max_time = max(timeline.keys())
    scores = np.array([timeline.get(t, 0) for t in range(max_time + 1)])

    return scores


# -------------------------------
# STEP 3: Detect peaks
# -------------------------------
def detect_peaks(scores, min_height=0.5, min_distance=30):
    peaks, properties = find_peaks(scores, height=min_height, distance=min_distance)
    return peaks, properties["peak_heights"]


# -------------------------------
# STEP 4: Generate clips
# -------------------------------
def generate_clips(peaks, scores, clip_length=60):
    clips = []

    for p in peaks:
        start = max(0, int(p - clip_length // 2))
        end = start + clip_length

        avg_score = np.mean(scores[start:end])

        clips.append({
            "start": start,
            "end": end,
            "score": float(avg_score)
        })

    # Sort best clips first
    clips = sorted(clips, key=lambda x: x["score"], reverse=True)

    return clips


# -------------------------------
# STEP 5: Format time
# -------------------------------
def format_time(seconds):
    m = seconds // 60
    s = seconds % 60
    return f"{int(m):02d}:{int(s):02d}"


# -------------------------------
# MAIN FUNCTION
# -------------------------------
def get_viral_clips(video_url, clip_length=60, top_n=5):
    markers = extract_heatmap(video_url)
    scores = build_timeline(markers)
    peaks, heights = detect_peaks(scores)

    clips = generate_clips(peaks, scores, clip_length)

    return clips[:top_n]


# -------------------------------
# RUN
# -------------------------------
if __name__ == "__main__":
    url = "https://www.youtube.com/watch?v=DjI04a5-7Ms"

    try:
        clips = get_viral_clips(url, clip_length=60, top_n=5)

        print("\n🔥 Top Viral Moments:\n")
        for i, clip in enumerate(clips, 1):
            print(f"{i}. {format_time(clip['start'])} → {format_time(clip['end'])} | score={clip['score']:.3f}")

    except Exception as e:
        print("❌ Error:", str(e))