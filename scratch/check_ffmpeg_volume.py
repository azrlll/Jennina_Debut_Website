import imageio_ffmpeg

ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
print("ffmpeg_exe:", ffmpeg_exe)

import subprocess
cmd = [ffmpeg_exe, "-i", r"assets\audio\swan-lake.mp3", "-filter:a", "volumedetect", "-f", "null", "-"]
res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
for line in res.stderr.split('\n'):
    if "volume" in line:
        print(line.strip())
