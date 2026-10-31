import shutil
import os
import hashlib

src = r"C:\Users\KEVIN CHRISTOPHER\.gemini\antigravity\brain\b4e57cab-2651-486a-a820-1d9d96787cfc\.user_uploaded\uploaded_media_1793469772693.mp3"
dst = r"assets\audio\swan-lake.mp3"

shutil.copyfile(src, dst)

size_src = os.path.getsize(src)
size_dst = os.path.getsize(dst)

with open(src, 'rb') as f1, open(dst, 'rb') as f2:
    h1 = hashlib.sha256(f1.read()).hexdigest()
    h2 = hashlib.sha256(f2.read()).hexdigest()

print(f"Copied {src} -> {dst}")
print(f"Source size: {size_src}, Dst size: {size_dst}")
print(f"SHA256 match: {h1 == h2} ({h1[:16]}...)")
