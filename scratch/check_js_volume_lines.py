with open('js/main.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i in range(1015, 1045):
    if i < len(lines):
        print(f"{i+1}: {lines[i]}", end='')
