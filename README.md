# YouTube Video Downloader

A clean, command-line Python application that downloads YouTube videos using the powerful `yt-dlp` library.

## Why yt-dlp?
This project uses `yt-dlp` instead of `pytube` because it is actively maintained, bypasses throttling, and handles YouTube's frequent backend changes without throwing HTTP 400 errors.

## How to Run
1. Install the required dependency:
   `pip install -r requirements.txt`
2. Run the script:
   `python main.py`
3. Paste the URL of the YouTube video when prompted. The video will be saved directly to your current folder.