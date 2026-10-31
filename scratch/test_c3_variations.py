from PIL import Image

f3 = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054829_2370d309.jpg"
im3 = Image.open(f3)

target_w = int(round(981 * (398 / 564))) # 692

# Crop 1: 22px left, 22px right
c3_1 = im3.crop((22, 0, 22 + target_w, 981)).resize((398, 564), Image.LANCZOS)
c3_1.save("scratch/test_c3_center.png")

# Crop 2: 40px left, 4px right
c3_2 = im3.crop((40, 0, 40 + target_w, 981)).resize((398, 564), Image.LANCZOS)
c3_2.save("scratch/test_c3_offset.png")

print("Saved test_c3_center and test_c3_offset")
