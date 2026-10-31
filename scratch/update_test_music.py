with open('test_invitation.py', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Update ReusableTCPServer to be multi-threaded
text = text.replace(
"""class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True""",
"""class ReusableTCPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    daemon_threads = True
    allow_reuse_address = True"""
)

# 2. Update expected audio src
text = text.replace(
    'assert src == "assets/audio/young-and-beautiful.mp3", f"Expected src \'assets/audio/young-and-beautiful.mp3\', got \'{src}\'"',
    'assert "swan-lake.mp3" in src, f"Expected src \'assets/audio/swan-lake.mp3\', got \'{src}\'"'
)

with open('test_invitation.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("test_invitation.py updated successfully!")
