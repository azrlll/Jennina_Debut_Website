import shutil
import os

os.makedirs("scratch/backup_women", exist_ok=True)
for i in [1, 2, 3]:
    src = f"assets/attire/attire-women-{i}.png"
    dst = f"scratch/backup_women/attire-women-{i}.png"
    shutil.copy(src, dst)
    print(f"Backed up {src} to {dst}")
