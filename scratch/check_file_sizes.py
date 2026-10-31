import os

for i in range(1, 7):
    p = f"assets/attire/attire-women-{i}.png"
    print(p, os.path.getsize(p), "bytes")
