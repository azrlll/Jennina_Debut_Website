from PIL import Image

f1 = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054789_c19c0934.jpg"
f2 = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054823_689ec2b0.jpg"
f3 = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054829_2370d309.jpg"

im1 = Image.open(f1)
im2 = Image.open(f2)
im3 = Image.open(f3)

print("Image 1 (mannequin brown shirt):", im1.size, "AR:", im1.width / im1.height)
print("Image 2 (guy in knit polo):", im2.size, "AR:", im2.width / im2.height)
print("Image 3 (guy in yellow polo):", im3.size, "AR:", im3.width / im3.height)

old1 = Image.open("assets/attire/attire-women-1.png")
old2 = Image.open("assets/attire/attire-women-2.png")
old3 = Image.open("assets/attire/attire-women-3.png")

print("Old 1:", old1.size, "AR:", old1.width / old1.height)
print("Old 2:", old2.size, "AR:", old2.width / old2.height)
print("Old 3:", old3.size, "AR:", old3.width / old3.height)
