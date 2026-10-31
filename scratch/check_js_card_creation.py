with open('js/main.js', 'r', encoding='utf-8') as f:
    js = f.read()

pos = js.find('// 2. Populate Outfits Gallery')
print(js[pos:pos+1500])
