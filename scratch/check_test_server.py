with open('test_invitation.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('TCPServer')
print(text[pos-100:pos+300])
