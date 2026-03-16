import yt_dlp

def get_video(link):
    dl_opts = {
        'format': 'best', 
        'outtmpl': '%(title)s.%(ext)s' # save as the actual youtube title
    }
    
    try:
        print("downloading... this might take a minute")
        with yt_dlp.YoutubeDL(dl_opts) as ydl:
            ydl.download([link])
        print("Success! Video saved.")
        
    except Exception as e:
        print("Oops, ran into an error:")
        print(e)

link = input("Paste the YouTube link here: ")

if link:
    get_video(link)
else:
    print("No link provided, exiting...")