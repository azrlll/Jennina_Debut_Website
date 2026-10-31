with open('js/main.js', 'r', encoding='utf-8') as f:
    js = f.read()

pos = js.find('function updateMusicButtonUI')
print(js[pos:pos+1000])
