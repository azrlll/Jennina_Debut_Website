with open('js/main.js', 'r', encoding='utf-8') as f:
    js = f.read()

target = """  /**
   * Official Invitation Lightbox Modal"""

music_code = """  /* ------------------------------------------------------------------------
     PHASE 6: ROYAL BACKGROUND MUSIC CONTROLLER
     Track: "Young and Beautiful" by Lana Del Rey
     Path: assets/audio/young-and-beautiful.mp3
     ------------------------------------------------------------------------ */
  const bgMusic = document.getElementById('bgMusic');
  const musicToggleBtn = document.getElementById('musicToggleBtn');
  let isMusicPlaying = false;
  let userManuallyPaused = false;

  function initBackgroundMusic() {
    if (!bgMusic || !musicToggleBtn) return;

    // Set default volume to 30% and ensure continuous looping while invitation is open
    bgMusic.volume = 0.30;
    bgMusic.loop = true;

    // Synchronize button UI with audio element state
    bgMusic.addEventListener('play', () => {
      isMusicPlaying = true;
      updateMusicButtonUI(true);
    });

    bgMusic.addEventListener('pause', () => {
      isMusicPlaying = false;
      updateMusicButtonUI(false);
    });

    bgMusic.addEventListener('ended', () => {
      if (isOpen && !userManuallyPaused) {
        bgMusic.play().catch(() => {});
      }
    });

    bgMusic.addEventListener('error', () => {
      isMusicPlaying = false;
      updateMusicButtonUI(false);
      console.info('[Royal Music] "assets/audio/young-and-beautiful.mp3" is not yet present on disk. The music controller is ready for when the user provides the audio file.');
    });

    // Toggle button click & keyboard handlers
    musicToggleBtn.addEventListener('click', (e) => {
      e.preventDefault();
      toggleBackgroundMusic();
    });

    musicToggleBtn.addEventListener('keydown', (e) => {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        toggleBackgroundMusic();
      }
    });
  }

  function playBackgroundMusic() {
    if (!bgMusic || userManuallyPaused) return;
    bgMusic.volume = 0.30;

    const playPromise = bgMusic.play();
    if (playPromise !== undefined) {
      playPromise.then(() => {
        isMusicPlaying = true;
        updateMusicButtonUI(true);
      }).catch((err) => {
        isMusicPlaying = false;
        updateMusicButtonUI(false);

        // If autoplay blocked by browser policy, unlock on next visitor interaction
        if (err && err.name === 'NotAllowedError') {
          const unlock = () => {
            if (!userManuallyPaused && isOpen) {
              bgMusic.play().catch(() => {});
            }
            window.removeEventListener('click', unlock, true);
            window.removeEventListener('touchstart', unlock, true);
          };
          window.addEventListener('click', unlock, { once: true, capture: true });
          window.addEventListener('touchstart', unlock, { once: true, capture: true });
        }
      });
    }
  }

  function pauseBackgroundMusic() {
    if (!bgMusic) return;
    bgMusic.pause();
    isMusicPlaying = false;
    updateMusicButtonUI(false);
  }

  function toggleBackgroundMusic() {
    if (!bgMusic) return;
    if (isMusicPlaying) {
      userManuallyPaused = true;
      pauseBackgroundMusic();
    } else {
      userManuallyPaused = false;
      playBackgroundMusic();
    }
  }

  function updateMusicButtonUI(playing) {
    if (!musicToggleBtn) return;
    if (playing) {
      musicToggleBtn.classList.add('is-playing');
      musicToggleBtn.setAttribute('aria-pressed', 'true');
      musicToggleBtn.setAttribute('title', 'Pause background music (Young and Beautiful by Lana Del Rey)');
      musicToggleBtn.setAttribute('aria-label', 'Pause background music (Young and Beautiful by Lana Del Rey)');
    } else {
      musicToggleBtn.classList.remove('is-playing');
      musicToggleBtn.setAttribute('aria-pressed', 'false');
      musicToggleBtn.setAttribute('title', 'Play background music (Young and Beautiful by Lana Del Rey)');
      musicToggleBtn.setAttribute('aria-label', 'Play background music (Young and Beautiful by Lana Del Rey)');
    }
  }

"""

j_lines = js.replace('\r\n', '\n')
if target in j_lines:
    j_lines = j_lines.replace(target, music_code + target, 1)
    with open('js/main.js', 'w', encoding='utf-8', newline='\r\n') as f:
        f.write(j_lines)
    print("js/main.js music functions added successfully.")
else:
    print("Warning: target not found in js/main.js")
