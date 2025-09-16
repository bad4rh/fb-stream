import subprocess
import time

url = "https://opopl.m3ake.com/hls/B1HD/index.m3u8"
user_agent = ""
referer = ""
origin = ""

fb_stream_url = "rtmps://live-api-s.facebook.com:443/rtmp/FB-122221483682102443-0-Ab3oepUKoUeoDJdaAQPB5eUG"

headers = ""
if user_agent:
    headers += f"User-Agent: {user_agent}\\r\\n"
if referer:
    headers += f"Referer: {referer}\\r\\n"
if origin:
    headers += f"Origin: {origin}\\r\\n"

while True:
    try:
        if headers:
            command = [
                "ffmpeg",
                "-re",
                "-headers",
                headers,
                "-i",
                url,
                "-vf",
                "scale=1280:720",
                "-c:v",
                "libx264",
                "-preset",
                "veryfast",
                "-b:v",
                "1500k",
                "-maxrate",
                "1800k",
                "-bufsize",
                "3000k",
                "-c:a",
                "aac",
                "-b:a",
                "96k",
                "-ar",
                "44100",
                "-f",
                "flv",
                fb_stream_url,
            ]
        else:
            command = [
                "ffmpeg",
                "-re",
                "-i",
                url,
                "-vf",
                "scale=1280:720",
                "-c:v",
                "libx264",
                "-preset",
                "veryfast",
                "-b:v",
                "1500k",
                "-maxrate",
                "1800k",
                "-bufsize",
                "3000k",
                "-c:a",
                "aac",
                "-b:a",
                "96k",
                "-ar",
                "44100",
                "-f",
                "flv",
                fb_stream_url,
            ]

        subprocess.Popen(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(60)

    except KeyboardInterrupt:
        print("Script stopped.")
        break
    except Exception as e:
        print(f"An error occurred: {e}")
        time.sleep(60)