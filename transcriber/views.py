from django.shortcuts import render
from django.http import HttpResponse
import yt_dlp
import os

def home(request):
    if request.method == "POST":
        youtube_link = request.POST.get("youtube_link")
        print("Received link:", youtube_link)

        try:
            os.makedirs("downloads", exist_ok=True)

            ydl_opts = {
                'format': 'bestaudio/best',
                'outtmpl': 'downloads/%(title)s.%(ext)s',
                'ffmpeg_location': 'C:/ffmpeg-7.1.1-essentials_build/bin',
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
                'postprocessor_args': [
                    '-vn'
                ],
                'prefer_ffmpeg': True,
                'keepvideo': False
            }
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([youtube_link])

            return HttpResponse("Audio downloaded successfully!")
        except Exception as e:
            print("Error:", e)
            return HttpResponse("Error: " + str(e))

    return render(request, "transcriber/home.html")

