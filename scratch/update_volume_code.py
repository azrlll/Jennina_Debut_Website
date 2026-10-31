with open('js/main.js', 'r', encoding='utf-8') as f:
    text = f.read()

text = text.replace(
    '// Set default volume to 30% and ensure continuous looping throughout the visit\n    bgMusic.volume = 0.30;',
    '// Set default volume to 100% for clear audibility on mobile phone speakers and desktop\n    bgMusic.volume = 1.0;'
)

with open('js/main.js', 'w', encoding='utf-8') as f:
    f.write(text)

print("Updated js/main.js")

with open('test_invitation.py', 'r', encoding='utf-8') as f:
    t_text = f.read()

t_text = t_text.replace(
    'assert round(vol, 2) == 0.30, f"Expected default volume 0.30 (30%), got {vol}"',
    'assert round(vol, 2) == 1.0, f"Expected default volume 1.0 (100%), got {vol}"'
)

with open('test_invitation.py', 'w', encoding='utf-8') as f:
    f.write(t_text)

print("Updated test_invitation.py")
