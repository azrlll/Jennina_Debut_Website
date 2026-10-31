from PIL import Image

# Let's save a combined image showing:
# 1. attire-women-1, 2, 3
# 2. attire-women-4, 5, 6
# 3. screenshot
# 4. the 3 new images

im1 = Image.open("assets/attire/attire-women-1.png")
im2 = Image.open("assets/attire/attire-women-2.png")
im3 = Image.open("assets/attire/attire-women-3.png")
im4 = Image.open("assets/attire/attire-women-4.png")
im5 = Image.open("assets/attire/attire-women-5.png")
im6 = Image.open("assets/attire/attire-women-6.png")

print(f"women 1: {im1.size}")
print(f"women 2: {im2.size}")
print(f"women 3: {im3.size}")
print(f"women 4: {im4.size}")
print(f"women 5: {im5.size}")
print(f"women 6: {im6.size}")
