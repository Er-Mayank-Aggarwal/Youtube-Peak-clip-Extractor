# 🎬 YouTube Peak Clip Extractor

Automatically extract the most engaging segments from a YouTube video and convert them into short video clips.

---

##  Features

* 🔍 Extracts engagement data (YouTube heatmap / markers)
* 📊 Detects most replayed ("viral") moments
* ✂️ Generates clips of configurable duration
* 🧠 Fallback support for videos without heatmaps

  * Uses timestamps (chapters) from description
* 🎥 Automatically downloads and cuts video clips

---

## 🧠 How It Works

1. Fetch YouTube video page
2. Extract engagement data:

   * `heatMarkers` (old format) OR
   * `markers + intensityScoreNormalized` (new format)
3. Build engagement timeline
4. Detect peaks using signal processing
5. Generate clips around peaks
6. (Optional) Download and cut video using ffmpeg

---

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/youtube-viral-clips.git
cd youtube-viral-clips
```

---

### 2. Install dependencies

```bash
pip install requests numpy scipy yt-dlp
```

---

### 3. Install FFmpeg

Required for video clipping.

* Windows: Download from https://ffmpeg.org and add to PATH
* Linux:

```bash
sudo apt install ffmpeg
```

---

## ▶️ Usage

### Basic: Get viral timestamps

```python
from main import get_viral_clips

url = "https://www.youtube.com/watch?v=VIDEO_ID"

clips = get_viral_clips(url, clip_length=60, top_n=5)

for clip in clips:
    print(clip)
```

---

### Generate video clips

```python
from main import generate_video_clips

files = generate_video_clips(url, clips)

print(files)
```

---

## 📊 Output Example

```text
🔥 Top Viral Moments:

1. 02:10 → 03:10
2. 05:45 → 06:45
3. 09:20 → 10:20
```

---

## ⚠️ Limitations

* Not all YouTube videos provide heatmap data
* Requires sufficient engagement (views + replays)
* YouTube structure may change over time

---

## 🧠 Fallback Strategy

If heatmap data is unavailable:

* Extract timestamps (chapters) from video description
* Use them as clip segments

---

## 🛠️ Tech Stack

* Python
* NumPy
* SciPy (peak detection)
* yt-dlp (video download)
* FFmpeg (video processing)

---

## 📌 Future Improvements

* 📈 Comment-based highlight detection
* 🧾 Subtitle-based importance scoring
* 🎯 Auto-ranking of clips
* 🌐 Streamlit web interface
* 📱 Shorts / Reels auto formatting

---

## 🤝 Contributing

Feel free to fork the repo and submit pull requests.

---

## 📜 License

This project is for educational purposes.

---

## ⭐ Acknowledgement

Inspired by YouTube's "Most Replayed" feature.
