# 🎬 YouTube Video Downloader

This script downloads videos from YouTube using [yt-dlp](https://github.com/yt-dlp/yt-dlp) in **up to 1080p** quality with the best available audio.  
It supports downloading via **search query** or from a list in a text file, and can use YouTube cookies for higher-quality downloads or restricted content.

It is now **compatible with both a local `ffmpeg` folder and a system-installed `ffmpeg`** on your OS.

---

## ✨ Features

- 🔍 Search and download videos directly from YouTube by name.
- 📥 Downloads in **MP4** (H.264 video + AAC audio).
- 🛠 Automatic merging of best video and audio streams.
- 📜 Video list configurable in `songs.txt` (one per line).
- 🍪 Optional `cookies.txt` support to bypass restrictions and improve quality.
- ⚙ Works on **Windows**, **macOS**, and **Linux**.

---

## ⚙ Requirements

1. **Python 3.8+**
2. Install dependencies: 

```
pip install yt-dlp
```

Have ffmpeg available in one of these ways:

📦 In the ffmpeg/bin/ folder next to the script.

🌍 Installed globally on your system and accessible from the terminal.

## 📜 Usage

1. Add the song names to songs.txt (one per line):

```
Queen - Bohemian Rhapsody
Daft Punk - One More Time
```

2. Run the script:

```
python download-video.py
```

The script will:

- Search each query on YouTube.
- Download the best available 1080p video + audio.
- Merge them into a single .mp4 file.
- Save the final files in the current folder.

### I did this for my DJ girlfriend, feel free to fork/download this
