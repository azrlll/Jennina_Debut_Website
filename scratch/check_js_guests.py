import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('js/main.js', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('guests: {')
print(text[pos:pos+2500])
