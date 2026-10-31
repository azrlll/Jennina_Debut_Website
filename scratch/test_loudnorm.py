import imageio_ffmpeg
import subprocess

ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
in_file = r"assets\audio\swan-lake.mp3"
out_file = r"scratch\swan-lake-boosted.mp3"

# Let's test a subtle compressor / normalizer that brings up the quiet parts
# EBU R128 loudness normalization (I=-14 LUFS, standard for web/streaming, peak -1.0 dB)
# Or dynaudnorm (dynamic audio normalizer) which specifically elevates quiet piano passages
cmd = [
    ffmpeg_exe, "-y", "-i", in_file,
    "-filter:a", "loudnorm=I=-14:TP=-1:LRA=11",
    "-b:a", "192k",
    out_file
]
subprocess.run(cmd, check=True)

# Detect volume of out_file
cmd_check = [ffmpeg_exe, "-i", out_file, "-filter:a", "volumedetect", "-f", "null", "-"]
res = subprocess.run(cmd_check, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
for line in res.stderr.split('\n'):
    if "volume" in line:
        print(line.strip())
