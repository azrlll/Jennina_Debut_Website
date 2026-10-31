for mod in ['pydub', 'soundfile', 'scipy', 'numpy', 'wave']:
    try:
        __import__(mod)
        print(f"{mod}: available")
    except ImportError:
        print(f"{mod}: not available")
