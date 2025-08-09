# Hi there! this is a video downloader I made for my DJ girlfriend,
# She was struggling with other programs that didn't always downloaded the videos in HD
# Also she needed to provide the links and this works with a simple query as well
# In order to use this you need to export your youtube cookies to a file, they ask for credentials
# I also made a mp3 version for her because she uses this all the time
import os
import subprocess
import yt_dlp
import sys
import shutil

def get_ffmpeg_path():
    local_ffmpeg = os.path.join(os.path.dirname(os.path.realpath(__file__)), 'ffmpeg', 'bin', 'ffmpeg.exe')
    if os.path.isfile(local_ffmpeg):
        return local_ffmpeg

    system_ffmpeg = shutil.which("ffmpeg")
    if system_ffmpeg:
        return system_ffmpeg

    raise FileNotFoundError(
        "❌ No se encontró ffmpeg. Instálalo o colócalo en 'ffmpeg/bin' dentro de la carpeta del script."
    )

SONG_LIST_FILE = 'songs.txt'
COOKIES_FILE = 'cookies.txt'

def download_video(video_name):
    title_container = {}

    def get_title_hook(d):
        if d['status'] == 'finished':
            title_container['filename'] = d['filename']

    ydl_opts = {
        'format': 'bestvideo[height<=1080]+bestaudio/best',
        'outtmpl': '%(title)s.%(ext)s',
        'merge_output_format': 'mp4',
        'noplaylist': True,
        'progress_hooks': [get_title_hook],
        'postprocessors': [{
            'key': 'FFmpegVideoConvertor',
            'preferedformat': 'mp4',
        }],
        'postprocessor_args': [
            '-c:v', 'libx264',
            '-preset', 'fast',
            '-crf', '23',
            '-c:a', 'aac',
            '-b:a', '192k'
        ],
        'ffmpeg_location': get_ffmpeg_path(),
        'cookiefile': COOKIES_FILE,
        'quiet': False,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            ydl.download([f"ytsearch:{video_name}"])
            downloaded_path = title_container.get('filename')
            if downloaded_path:
                print(f"✅ Video descargado: {downloaded_path}")
        except Exception as e:
            print(f"❌ Error descargando {video_name}: {e}")

def main():
    with open(SONG_LIST_FILE, 'r', encoding='utf-8') as f:
        videos = [line.strip() for line in f if line.strip()]

    for video in videos:
        print(f"\n🎬 Descargando video: {video}")
        download_video(video)

if __name__ == '__main__':
    main()
    input("\nPresiona Enter para salir...")
