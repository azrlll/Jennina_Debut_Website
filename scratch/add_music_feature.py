# Script to add Background Music feature
import re

# 1. Update index.html
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

target_html = """    </section>

        <!-- Lightbox Modal for Fullscreen Official Invitation Inspection -->"""

replacement_html = """    </section>

    <!-- Floating Royal Background Music Controller -->
    <div class="royal-music-controller" id="musicController" aria-label="Background Music Controls">
      <audio id="bgMusic" preload="auto" loop src="assets/audio/young-and-beautiful.mp3">
        <source src="assets/audio/young-and-beautiful.mp3" type="audio/mpeg">
      </audio>
      <button type="button" 
              class="royal-music-btn" 
              id="musicToggleBtn" 
              aria-label="Play background music: Young and Beautiful by Lana Del Rey" 
              aria-pressed="false"
              title="Play background music (Young and Beautiful by Lana Del Rey)">
        <span class="music-icon-wrapper" aria-hidden="true">
          <svg class="music-svg music-icon-play" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <path d="M9 18V5l12-2v13"></path>
            <circle cx="6" cy="18" r="3" fill="currentColor"></circle>
            <circle cx="18" cy="16" r="3" fill="currentColor"></circle>
          </svg>
          <svg class="music-svg music-icon-pause" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <rect x="6" y="4" width="4" height="16" rx="1" fill="currentColor"></rect>
            <rect x="14" y="4" width="4" height="16" rx="1" fill="currentColor"></rect>
          </svg>
        </span>
      </button>
    </div>

    <!-- Lightbox Modal for Fullscreen Official Invitation Inspection -->"""

h_lines = html.replace('\r\n', '\n')
if target_html in h_lines:
    h_lines = h_lines.replace(target_html, replacement_html, 1)
    with open('index.html', 'w', encoding='utf-8', newline='\r\n') as f:
        f.write(h_lines)
    print("index.html updated successfully with music controller markup.")
else:
    print("Warning: target_html not found in index.html")


# 2. Update css/style.css
with open('css/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

music_css = """
/* ==========================================================================
   FLOATING ROYAL BACKGROUND MUSIC CONTROLLER
   Song: "Young and Beautiful" by Lana Del Rey
   ========================================================================== */
.royal-music-controller {
  position: fixed;
  bottom: clamp(18px, 3.5vw, 28px);
  right: clamp(18px, 3.5vw, 28px);
  z-index: 1000;
  display: flex;
  align-items: center;
  justify-content: center;
}

.royal-music-btn {
  width: clamp(44px, 5vw, 48px);
  height: clamp(44px, 5vw, 48px);
  border-radius: 50%;
  background: radial-gradient(circle at 35% 35%, #0B3D30 0%, #03231B 70%, #011410 100%);
  border: 2px solid var(--royal-gold, #D4AF37);
  outline: 1.5px solid rgba(254, 232, 150, 0.45);
  outline-offset: -3.5px;
  color: #FEE896;
  box-shadow: 0 4px 14px rgba(0, 0, 0, 0.45), 0 0 10px rgba(212, 175, 55, 0.25);
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 0;
  margin: 0;
  position: relative;
  transition: transform 0.35s cubic-bezier(0.16, 1, 0.3, 1), 
              box-shadow 0.35s ease, 
              border-color 0.35s ease, 
              background-color 0.35s ease;
  user-select: none;
  -webkit-tap-highlight-color: transparent;
  touch-action: manipulation;
}

.royal-music-btn:hover,
.royal-music-btn:focus-visible {
  transform: scale(1.08);
  border-color: #FFF2B2;
  box-shadow: 0 6px 18px rgba(0, 0, 0, 0.55), 0 0 16px rgba(212, 175, 55, 0.65);
  outline: none;
}

.royal-music-btn:active {
  transform: scale(0.96);
}

.music-icon-wrapper {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 22px;
  height: 22px;
  position: relative;
  color: #FEE896;
  transition: transform 0.3s ease;
}

.music-svg {
  width: 20px;
  height: 20px;
  display: block;
  transition: opacity 0.3s ease, transform 0.3s ease;
}

.music-icon-pause {
  display: none;
}

/* Playing State: Subtle gentle royal glow */
.royal-music-btn.is-playing {
  border-color: #FFF2B2;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.5), 
              0 0 20px rgba(212, 175, 55, 0.8), 
              0 0 10px rgba(254, 232, 150, 0.85);
  animation: royalMusicGlow 2.8s ease-in-out infinite alternate;
}

.royal-music-btn.is-playing .music-icon-wrapper {
  animation: gentleMusicNoteSway 3s ease-in-out infinite alternate;
}

.royal-music-btn.is-playing:hover .music-icon-play {
  display: none;
}

.royal-music-btn.is-playing:hover .music-icon-pause {
  display: block;
}

@keyframes royalMusicGlow {
  0% {
    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.45), 
                0 0 12px rgba(212, 175, 55, 0.6), 
                0 0 6px rgba(254, 232, 150, 0.5);
  }
  100% {
    box-shadow: 0 6px 22px rgba(0, 0, 0, 0.6), 
                0 0 24px rgba(212, 175, 55, 0.95), 
                0 0 14px rgba(254, 232, 150, 0.95);
  }
}

@keyframes gentleMusicNoteSway {
  0% {
    transform: rotate(-4deg);
  }
  100% {
    transform: rotate(4deg);
  }
}
"""

c_lines = css.replace('\r\n', '\n')

# Add reduced motion support
reduced_target = """  .color-swatch-item.swatch-selected .swatch-color-circle {
    transform: none !important;
  }"""

reduced_add = """  .color-swatch-item.swatch-selected .swatch-color-circle {
    transform: none !important;
  }
  .royal-music-btn,
  .royal-music-btn.is-playing,
  .royal-music-btn.is-playing .music-icon-wrapper {
    animation: none !important;
    transition: none !important;
    transform: none !important;
  }"""

if reduced_target in c_lines:
    c_lines = c_lines.replace(reduced_target, reduced_add, 1)

c_lines = c_lines + "\n" + music_css

with open('css/style.css', 'w', encoding='utf-8', newline='\r\n') as f:
    f.write(c_lines)
print("css/style.css updated successfully with music button styles.")


# 3. Update js/main.js
with open('js/main.js', 'r', encoding='utf-8') as f:
    js = f.read()

j_lines = js.replace('\r\n', '\n')

# A. Insert playBackgroundMusic in openInvitation
open_target = """    // Step 1: Start unrolling and curtain parting
    body.classList.add('scroll-opening');"""

open_replacement = """    // Play background music (Young and Beautiful by Lana Del Rey)
    playBackgroundMusic();

    // Step 1: Start unrolling and curtain parting
    body.classList.add('scroll-opening');"""

if open_target in j_lines:
    j_lines = j_lines.replace(open_target, open_replacement, 1)
else:
    print("Warning: open_target not found in js/main.js")

# In openInvitation for prefersReducedMotion:
open_reduced_target = """      isOpen = true;
      isOpening = false;
      announce("Jennina's 18th Birthday invitation is now displayed.");"""

open_reduced_replacement = """      isOpen = true;
      isOpening = false;
      playBackgroundMusic();
      announce("Jennina's 18th Birthday invitation is now displayed.");"""

if open_reduced_target in j_lines:
    j_lines = j_lines.replace(open_reduced_target, open_reduced_replacement, 1)
else:
    print("Warning: open_reduced_target not found in js/main.js")

# B. Insert pauseBackgroundMusic in closeInvitation
close_target = """  function closeInvitation() {
    if (isOpening || !isOpen) return;"""

close_replacement = """  function closeInvitation() {
    if (isOpening || !isOpen) return;

    // Pause background music when scroll is rolled up
    pauseBackgroundMusic();"""

if close_target in j_lines:
    j_lines = j_lines.replace(close_target, close_replacement, 1)
else:
    print("Warning: close_target not found in js/main.js")

# C. Add Background Music controller functions before initInvitationLightbox
lightbox_func_target = """  /**
   * Initializes Lightbox for Fullscreen Official Invitation Image Inspection
   */"""

music_controller_code = """  /* ------------------------------------------------------------------------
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

""" + lightbox_func_target

if lightbox_func_target in j_lines:
    j_lines = j_lines.replace(lightbox_func_target, music_controller_code, 1)
else:
    print("Warning: lightbox_func_target not found in js/main.js")

# D. Call initBackgroundMusic in initialization block
init_target = """  initInvitationLightbox();"""

init_replacement = """  initInvitationLightbox();
  initBackgroundMusic();"""

if init_target in j_lines:
    j_lines = j_lines.replace(init_target, init_replacement, 1)
else:
    print("Warning: init_target not found in js/main.js")

with open('js/main.js', 'w', encoding='utf-8', newline='\r\n') as f:
    f.write(j_lines)
print("js/main.js updated successfully with music controller logic.")
