import os

for f in ["scratch/test_c1.png", "scratch/test_c2.png", "scratch/test_c3.png"]:
    print(f, os.path.getsize(f), "bytes")
