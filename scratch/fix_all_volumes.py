with open('js/main.js', 'r', encoding='utf-8') as f:
    text = f.read()

count = text.count('bgMusic.volume = 0.30;')
print(f"Found {count} occurrences of bgMusic.volume = 0.30;")

text = text.replace('bgMusic.volume = 0.30;', 'bgMusic.volume = 1.0;')

with open('js/main.js', 'w', encoding='utf-8') as f:
    f.write(text)

print("Updated all occurrences to bgMusic.volume = 1.0;")
