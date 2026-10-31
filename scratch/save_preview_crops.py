from PIL import Image

f1 = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054789_c19c0934.jpg"
f2 = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054823_689ec2b0.jpg"
f3 = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054829_2370d309.jpg"

im1 = Image.open(f1)
im2 = Image.open(f2)
im3 = Image.open(f3)

# Option A: Exact target 398x564 with intelligent cropping
# im1: (681, 1024)
# In im1, head of mannequin starts at y=60, feet at y=980.
# If we keep width=681, height = 681 / (398/564) = 965.
# If we crop from y=40 to y=1005 (or y=20 to y=985), we keep the wooden finial neck and the shoes!
crop1_a = im1.crop((0, 30, 681, 30 + 965)).resize((398, 564), Image.LANCZOS)
crop1_a.save("scratch/crop1_a.png")

# im2: (576, 1024)
# In im2, where is the head and where are the hands/pants?
# Let's inspect slices of im2:
# top of hair: let's find y
crop2_a = im2.crop((0, 50, 576, 50 + 816)).resize((398, 564), Image.LANCZOS)
crop2_a.save("scratch/crop2_a.png")

# im3: (736, 981)
# target width for height 981 is 981 * (398/564) = 692.2
# 736 - 692 = 44px crop from sides (e.g. 22px left, 22px right).
crop3_a = im3.crop((22, 0, 714, 981)).resize((398, 564), Image.LANCZOS)
crop3_a.save("scratch/crop3_a.png")

print("Option A previews saved.")
