import shutil
import os

orig = r"assets\audio\swan-lake.mp3"
backup = r"scratch\swan-lake-original.mp3"
boosted = r"scratch\swan-lake-dynaudnorm.mp3"

# Backup original
if not os.path.exists(backup):
    shutil.copyfile(orig, backup)
    print(f"Backed up original to {backup}")

# Replace with boosted
shutil.copyfile(boosted, orig)
print(f"Replaced {orig} with boosted dynaudnorm version (size: {os.path.getsize(orig)} bytes)")
