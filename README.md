# YouTube High-Res Video Downloader

A lightweight Python GUI application built with **Tkinter** and **yt-dlp** designed to download YouTube videos in up to **1440p / 4K at 60 FPS**, targeting the highest available bitrate and packaging cleanly into `.mp4` files.

---

## Features

- **Up to 4K / 1440p 60 FPS:** Downloads resolutions above 1080p tailored for high-resolution monitors (e.g., 1440p displays and live video wallpapers like Smart Video Wallpaper Reborn).
- **High-Bitrate Prioritization:** Prioritizes high framerates (60 FPS), HDR, and maximum bitrate streams.
- **Clean `.mp4` Output:** Automatically merges separate video and audio streams seamlessly using FFmpeg.
- **Simple GUI:**
  - YouTube URL input.
  - Resolution selector (4K, 1440p, 1080p, 720p).
  - Directory picker.
  - Progress bar showing percentage, download speed, and ETA.
- **Linux Integration:** Includes a launcher shell script and a `.desktop` shortcut file.

---

## Prerequisites

Make sure you have **Python 3**, **FFmpeg**, and **Tk** installed on your system.

### On Arch Linux / Manjaro:
```bash
sudo pacman -S python ffmpeg tk
```

### On Ubuntu / Debian / Mint:
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv ffmpeg python3-tk
```

---

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/<your-username>/<repo-name>.git
   cd <repo-name>
   ```

2. **Set up a virtual environment:**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   - On **Bash / Zsh**:
     ```bash
     source venv/bin/activate
     ```
   - On **Fish**:
     ```bash
     source venv/bin/activate.fish
     ```

4. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## Usage

### Run via Terminal:
```bash
python video_downloader.py
```

### Run via Desktop Shortcut (Linux):
Make the scripts executable:
```bash
chmod +x run_downloader.sh "Video Downloader.desktop"
```
You can now double-click `run_downloader.sh` or copy `Video Downloader.desktop` to `~/.local/share/applications/` to access it from your application launcher.

---

## License

This project is licensed under the MIT License - see the LICENSE file for details.
