import imageio_ffmpeg
import subprocess

ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
in_file = r"assets\audio\swan-lake.mp3"
out_file = r"scratch\swan-lake-dynaudnorm.mp3"

cmd = [
    ffmpeg_exe, "-y", "-i", in_file,
    "-vn",
    "-filter:a", "dynaudnorm=f=150:g=15:m=10.0:p=0.95",
    "-b:a", "192k",
    out_file
]
subprocess.run(cmd, check=True)

cmd_check = [ffmpeg_exe, "-i", out_file, "-filter:a", "volumedetect", "-f", "null", "-"]
res = subprocess.run(cmd_check, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
for line in res.stderr.split('\n'):
    if "volume" in line:
        print(line.strip())
