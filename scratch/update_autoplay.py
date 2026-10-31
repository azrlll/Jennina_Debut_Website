# Update index.html and js/main.js for Autoplay on website open
import re

# 1. Update index.html
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

target_html = '<audio id="bgMusic" preload="auto" loop src="assets/audio/young-and-beautiful.mp3">'
repl_html = '<audio id="bgMusic" preload="auto" autoplay loop src="assets/audio/young-and-beautiful.mp3">'

if target_html in html:
    html = html.replace(target_html, repl_html, 1)
    with open('index.html', 'w', encoding='utf-8', newline='\r\n') as f:
        f.write(html)
    print("index.html updated with autoplay attribute.")
else:
    print("target_html not found in index.html")


# 2. Update js/main.js
with open('js/main.js', 'r', encoding='utf-8') as f:
    js = f.read()

j_lines = js.replace('\r\n', '\n')

# In closeInvitation: Do not forcibly pause music when rolling up scroll if user wants music throughout the site
old_close = """  function closeInvitation() {
    if (isOpening || !isOpen) return;

    // Pause background music when scroll is rolled up
    pauseBackgroundMusic();"""

new_close = """  function closeInvitation() {
    if (isOpening || !isOpen) return;"""

if old_close in j_lines:
    j_lines = j_lines.replace(old_close, new_close, 1)
    print("Updated closeInvitation to keep background music playing.")

# Update initBackgroundMusic and playBackgroundMusic
old_music_block = """  function initBackgroundMusic() {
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
  }"""

new_music_block = """  function initBackgroundMusic() {
    if (!bgMusic || !musicToggleBtn) return;

    // Set default volume to 30% and ensure continuous looping throughout the visit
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
      if (!userManuallyPaused) {
        bgMusic.play().catch(() => {});
      }
    });

    bgMusic.addEventListener('error', () => {
      isMusicPlaying = false;
      updateMusicButtonUI(false);
      console.info('[Royal Music] Audio could not be loaded or file is missing.');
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

    // Autoplay once visitors open the website
    attemptAutoplayOnSiteOpen();
  }

  /**
   * Automatically play music as soon as the visitor opens the website.
   * If browser autoplay policy requires a user gesture, seamlessly start
   * on the very first interaction (click, tap, scroll, touch) anywhere on the page.
   */
  function attemptAutoplayOnSiteOpen() {
    if (!bgMusic) return;
    bgMusic.volume = 0.30;

    const playPromise = bgMusic.play();
    if (playPromise !== undefined) {
      playPromise.then(() => {
        isMusicPlaying = true;
        updateMusicButtonUI(true);
      }).catch((err) => {
        isMusicPlaying = false;
        updateMusicButtonUI(false);

        // Browser autoplay policy blocked immediate audio;
        // Start playing on the very first interaction anywhere on the website
        const interactionEvents = ['click', 'touchstart', 'touchend', 'pointerdown', 'keydown', 'scroll'];
        const unlockAndPlay = () => {
          if (!userManuallyPaused) {
            bgMusic.volume = 0.30;
            bgMusic.play().then(() => {
              isMusicPlaying = true;
              updateMusicButtonUI(true);
            }).catch(() => {});
          }
          interactionEvents.forEach(evt => {
            window.removeEventListener(evt, unlockAndPlay, { capture: true });
          });
        };

        interactionEvents.forEach(evt => {
          window.addEventListener(evt, unlockAndPlay, { capture: true, once: true });
        });
      });
    }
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
      });
    }
  }"""

if old_music_block in j_lines:
    j_lines = j_lines.replace(old_music_block, new_music_block, 1)
    print("Updated initBackgroundMusic and added attemptAutoplayOnSiteOpen.")
else:
    print("Warning: old_music_block not found in js/main.js")

with open('js/main.js', 'w', encoding='utf-8', newline='\r\n') as f:
    f.write(j_lines)
print("js/main.js successfully updated.")
