import subprocess
import time
from datetime import datetime

url = "http://goiptv.co:8080/rklocal071234/3V9bC7tason/4802"
user_agent = ""
referer = ""
origin = ""

fb_stream_url = "rtmps://live-api-s.facebook.com:443/rtmp/FB-122165713106873320-0-Ab4C6dj5FuGg2LzWawuMFnml"

overlay_text = "WhatsApp 07 10 94 06 36 | SKY LIVE *6"

headers = ""
if user_agent:
    headers += f"User-Agent: {user_agent}\r\n"
if referer:
    headers += f"Referer: {referer}\r\n"
if origin:
    headers += f"Origin: {origin}\r\n"

while True:
    try:
        print(f"[{datetime.now().strftime('%H:%M:%S')}] بدء البث...")

        command = [
            "ffmpeg", "-re",
            "-headers", headers,
            "-i", url,
            "-vf",
            f"drawtext=text='{overlay_text}':fontcolor=white:fontsize=22:"
            f"x=(w-text_w)/2:y=h-th-15:box=1:boxcolor=black@1:boxborderw=5",
            "-c:v", "libx264", "-preset", "ultrafast",
            "-c:a", "aac",
            "-f", "flv", fb_stream_url
        ]

        process = subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"[{datetime.now().strftime('%H:%M:%S')}] توقف البث. إعادة المحاولة بعد 60 ثوانٍ...")

        time.sleep(40)

    except KeyboardInterrupt:
        print(f"تم إيقاف السكريبت يدويًا.")
        break

    except Exception as e:
        print(f"حدث خطأ غير متوقع: {e}")
        time.sleep(40)
