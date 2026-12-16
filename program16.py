import yt_dlp as ydl
with ydl.youtube as ydl:
 url=input("enter url of yt video")
 ydl.download([url])