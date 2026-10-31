from PIL import Image, ImageOps

f1 = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054789_c19c0934.jpg"
f2 = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054823_689ec2b0.jpg"
f3 = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054829_2370d309.jpg"

im1 = Image.open(f1)
im2 = Image.open(f2)
im3 = Image.open(f3)

# For im1:
# y=[48, 48+965] = [48, 1013]
# Notice 48 < 62 (headroom) and 1013 > 1011 (shoes preserved!)
c1 = im1.crop((0, 48, 681, 48 + 965)).resize((398, 564), Image.LANCZOS)
c1.save("scratch/test_c1.png")

# For im2:
# Top hair is at 83.
# If we start at y=25:
# 25 + 816 = 841
c2 = im2.crop((0, 25, 576, 25 + 816)).resize((398, 564), Image.LANCZOS)
c2.save("scratch/test_c2.png")

# For im3:
# In im3: (736, 981).
# Top hair is around y=40, bottom shoes around y=965.
# Target width for 981 is 692.
# 736 - 692 = 44px crop from sides.
# If we crop (22, 0, 22+692, 981):
c3 = im3.crop((22, 0, 22 + 692, 981)).resize((398, 564), Image.LANCZOS)
c3.save("scratch/test_c3.png")

print("Generated test_c1, test_c2, test_c3")
