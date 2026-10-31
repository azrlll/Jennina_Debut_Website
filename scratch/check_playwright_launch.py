with open('test_invitation.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('launch(')
print(text[pos-50:pos+200])
