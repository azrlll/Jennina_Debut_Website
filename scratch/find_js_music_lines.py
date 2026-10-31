with open('js/main.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if 'initBackgroundMusic' in l or 'updateMusicButtonUI' in l or 'Young and Beautiful' in l:
        print(f"{i+1}: {l.strip()}")
