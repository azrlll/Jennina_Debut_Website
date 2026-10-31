from PIL import Image

for i in range(1, 6):
    im = Image.open(f"assets/attire/attire-men-{i}.png")
    print(f"men-{i}: {im.size}, AR: {im.width / im.height:.4f}")
