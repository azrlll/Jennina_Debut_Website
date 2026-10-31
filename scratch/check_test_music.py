with open('test_invitation.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('PHASE 6: ROYAL BACKGROUND MUSIC CONTROLLER')
print(text[pos:pos+1500])
