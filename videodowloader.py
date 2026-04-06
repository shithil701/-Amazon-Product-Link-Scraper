import requests

def download_video(url, filename):
    with requests.get(url, stream=True) as r:
        r.raise_for_status()
        with open(filename, 'wb') as f:
            for chunk in r.iter_content(chunk_size=8192):
                f.write(chunk)
    print(f"Downloaded {filename}")

# Example usage
video_url = "https://videos.openai.com/vg-assets/assets%2Ftask_01jwv4dvm1efqtxgh5gt0kanvp%2Ftask_01jwv4dvm1efqtxgh5gt0kanvp_genid_7f374120-20b1-4034-9779-d4259c637544_25_06_03_14_56_669354%2Fvideos%2F00000_850830489%2Fld.mp4?st=2025-06-03T14%3A31%3A01Z&se=2025-06-09T15%3A31%3A01Z&sks=b&skt=2025-06-03T14%3A31%3A01Z&ske=2025-06-09T15%3A31%3A01Z&sktid=a48cca56-e6da-484e-a814-9c849652bcb3&skoid=3d249c53-07fa-4ba4-9b65-0bf8eb4ea46a&skv=2019-02-02&sv=2018-11-09&sr=b&sp=r&spr=https%2Chttp&sig=EjiwOAElsUkl4%2FOlCFmK73sjWTS8Nja%2B2ZgMw2jd5c8%3D&az=oaivgprodscus"
download_video(video_url, "my_video.mp4")
