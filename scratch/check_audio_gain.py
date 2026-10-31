import wave
import subprocess
import os

# Check if ffmpeg or python wave / audio libraries can inspect the volume
audio_path = r"assets\audio\swan-lake.mp3"
print(f"File size: {os.path.getsize(audio_path)} bytes")

# Check if ffmpeg is available
try:
    res = subprocess.run(["ffmpeg", "-version"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    print("ffmpeg available:", res.stdout.split('\n')[0])
    has_ffmpeg = True
except Exception as e:
    print("ffmpeg not available:", e)
    has_ffmpeg = False

if has_ffmpeg:
    # Run volumedetect filter
    cmd = ["ffmpeg", "-i", audio_path, "-filter:a", "volumedetect", "-f", "null", "-"]
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    for line in res.stderr.split('\n'):
        if "max_volume" in line or "mean_volume" in line:
            print(line.strip())
