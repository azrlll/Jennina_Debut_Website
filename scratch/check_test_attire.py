with open('test_invitation.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    if "Testing Interactive Attire Color Selection" in line:
        for j in range(max(0, i-50), min(len(lines), i+60)):
            print(f"{j+1}: {lines[j]}", end='')
