from PIL import Image

f1 = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054789_c19c0934.jpg"
f2 = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054823_689ec2b0.jpg"
f3 = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054829_2370d309.jpg"

im1 = Image.open(f1)
im2 = Image.open(f2)
im3 = Image.open(f3)

# 1. Process Image 1 (brown shirt on mannequin) -> assets/attire/attire-women-1.png
# Size: (398, 564)
# Keep the finial at top and shoes at bottom:
c1 = im1.crop((0, 48, 681, 48 + 965)).resize((398, 564), Image.LANCZOS)
c1.save("assets/attire/attire-women-1.png", format="PNG", optimize=True)

# 2. Process Image 2 (Asian man in ribbed knit polo) -> assets/attire/attire-women-2.png
# Size: (398, 564)
# Keep head at top with nice headroom, arms, polo, trousers down to lower shins:
c2 = im2.crop((0, 25, 576, 25 + 816)).resize((398, 564), Image.LANCZOS)
c2.save("assets/attire/attire-women-2.png", format="PNG", optimize=True)

# 3. Process Image 3 (man in mustard yellow polo) -> assets/attire/attire-women-3.png
# Size: (398, 564)
# Nicely centered, keeping full model head to shoes:
target_w = int(round(981 * (398 / 564))) # 692
c3 = im3.crop((35, 0, 35 + target_w, 981)).resize((398, 564), Image.LANCZOS)
c3.save("assets/attire/attire-women-3.png", format="PNG", optimize=True)

print("Saved new images to assets/attire/attire-women-1.png, 2.png, 3.png")
