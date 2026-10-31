f = r"C:\Users\KEVIN CHRISTOPHER\.gemini\antigravity\brain\b4e57cab-2651-486a-a820-1d9d96787cfc\.user_uploaded\uploaded_media_1793469772693.mp3"

with open(f, 'rb') as fp:
    header = fp.read(128)
    print("Header bytes:", header[:32])

# Try reading ID3 tags
try:
    import mutagen
    from mutagen.mp3 import MP3
    audio = MP3(f)
    print("Length:", audio.info.length)
    print("Bitrate:", audio.info.bitrate)
    for k, v in audio.items():
        print(k, v)
except Exception as e:
    print("Mutagen not available or error:", e)
    # Manual ID3v2 parse:
    if header.startswith(b'ID3'):
        print("ID3v2 detected, reading tags:")
        with open(f, 'rb') as fp:
            data = fp.read(4096)
            import re
            strings = re.findall(rb'[A-Za-z0-9\s,\-\.\(\)\'\"]{4,}', data)
            print("Found text strings in header:", [s.decode('latin-1', 'ignore') for s in strings[:15]])
