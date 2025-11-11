from pytubefix import YouTube

link = input("Enter the YouTube URL:")
yt = YouTube(link)


print("Downloading....")

video = yt.streams.get_highest_resolution()

video.download()

print("Video downloaded successfully")
