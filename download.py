import os
import requests
import yt_dlp
import subprocess

os.makedirs("output", exist_ok=True)

url = os.getenv("AUDIO_URL") or input(
    "Enter audio or YouTube URL: "
).strip()

if "youtube.com" in url or "youtu.be" in url:

    print("Downloading YouTube audio...")

    options = {
        "format": "bestaudio/best",
        "outtmpl": "output/audio.%(ext)s",
        "noplaylist": True,
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "flac"
            }
        ]
    }

    cookie_file = os.getenv("YOUTUBE_COOKIES_FILE")
    if cookie_file:
        options["cookiefile"] = cookie_file

    with yt_dlp.YoutubeDL(options) as ydl:
        ydl.download([url])

else:

    print("Downloading direct audio...")

    response = requests.get(url, timeout=60)
    response.raise_for_status()

    with open("output/temp_audio", "wb") as file:
        file.write(response.content)

    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-i",
            "output/temp_audio",
            "output/audio.flac"
        ],
        check=True
    )

    os.remove("output/temp_audio")

print("Audio downloaded successfully!")