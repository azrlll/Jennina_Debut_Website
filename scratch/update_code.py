import re

# 1. Update css/style.css
with open('css/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

# Replace swatch and gallery block
old_css_part = """/* Attire Outfit Gallery Grids */
.attire-gallery-grid {
  display: grid;
  gap: clamp(12px, 2vw, 18px);
  width: 100%;
  margin-top: 10px;
}

/* 5 Men's Outfits Grid */
#galleryRoses {
  grid-template-columns: repeat(5, 1fr);
}

/* 6 Women's Outfits Grid */
#galleryGuests {
  grid-template-columns: repeat(6, 1fr);
}

.attire-photo-card {
  display: flex;
  flex-direction: column;
  transition: transform 0.35s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.35s ease;
}

.attire-photo-card:hover {
  transform: translateY(-5px) scale(1.02);
}

.photo-frame-inner {
  position: relative;
  background-color: #FAF3E0;
  border: 2px solid var(--royal-gold);
  outline: 2px double rgba(212, 175, 55, 0.7);
  outline-offset: -5px;
  border-radius: 10px;
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.4), 0 0 10px rgba(212, 175, 55, 0.2);
  overflow: hidden;
}

.attire-photo-card:hover .photo-frame-inner {
  box-shadow: 0 14px 28px rgba(0, 0, 0, 0.5), 0 0 18px rgba(212, 175, 55, 0.45);
  border-color: #F8E085;
}"""

new_css_part = """/* Active Selected Swatch State */
.color-swatch-item.swatch-selected {
  background: rgba(212, 175, 55, 0.22);
  transform: translateY(-3px) scale(1.05);
}

.color-swatch-item.swatch-selected .swatch-color-circle {
  outline: 3px solid #FEE896;
  outline-offset: 3px;
  border-color: #FFF2B2;
  box-shadow: 0 0 16px rgba(212, 175, 55, 0.95), 0 0 8px rgba(254, 232, 150, 0.85);
  transform: scale(1.12);
}

.color-swatch-item.swatch-selected .swatch-color-name {
  color: #01261F;
  font-weight: 900;
  text-shadow: 0 0 8px rgba(212, 175, 55, 0.55);
}

/* Attire Outfit Gallery Grids */
.attire-gallery-grid {
  display: grid;
  gap: clamp(12px, 2vw, 18px);
  width: 100%;
  margin-top: 10px;
}

/* 5 Men's Outfits Grid */
#galleryRoses {
  grid-template-columns: repeat(5, 1fr);
}

/* 6 Women's Outfits Grid */
#galleryGuests {
  grid-template-columns: repeat(6, 1fr);
}

.attire-photo-card {
  display: flex;
  flex-direction: column;
  transition: transform 0.4s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.4s ease, opacity 0.4s ease, filter 0.4s ease;
  will-change: transform, opacity;
}

.attire-photo-card:hover {
  transform: translateY(-5px) scale(1.02);
}

.photo-frame-inner {
  position: relative;
  background-color: #FAF3E0;
  border: 2px solid var(--royal-gold);
  outline: 2px double rgba(212, 175, 55, 0.7);
  outline-offset: -5px;
  border-radius: 10px;
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.4), 0 0 10px rgba(212, 175, 55, 0.2);
  overflow: hidden;
  transition: border-color 0.4s ease, outline-color 0.4s ease, box-shadow 0.4s ease;
}

.attire-photo-card:hover .photo-frame-inner {
  box-shadow: 0 14px 28px rgba(0, 0, 0, 0.5), 0 0 18px rgba(212, 175, 55, 0.45);
  border-color: #F8E085;
}

/* ==========================================================================
   INTERACTIVE COLOR SELECTION: FILTERING, HIGHLIGHTING & DIMMING
   ========================================================================== */

/* Dimmed non-matching outfits */
.attire-gallery-grid.has-active-filter .attire-photo-card.card-dimmed {
  opacity: 0.38;
  transform: scale(0.96);
  filter: grayscale(20%) contrast(0.92);
}

.attire-gallery-grid.has-active-filter .attire-photo-card.card-dimmed:hover {
  opacity: 0.65;
  transform: scale(0.98);
  filter: none;
}

/* Highlighted matching outfits */
.attire-gallery-grid.has-active-filter .attire-photo-card.card-highlighted {
  opacity: 1;
  transform: translateY(-7px) scale(1.04);
  filter: none;
  z-index: 2;
}

.attire-gallery-grid.has-active-filter .attire-photo-card.card-highlighted .photo-frame-inner {
  border-color: #FEE896;
  outline: 3px solid #D4AF37;
  outline-offset: -3px;
  box-shadow: 0 16px 36px rgba(0, 0, 0, 0.6), 0 0 25px rgba(212, 175, 55, 0.85), 0 0 12px rgba(254, 232, 150, 0.95);
  animation: royalGoldPulse 2.4s ease-in-out infinite alternate;
}

@keyframes royalGoldPulse {
  0% {
    box-shadow: 0 14px 30px rgba(0, 0, 0, 0.55), 0 0 16px rgba(212, 175, 55, 0.75), 0 0 8px rgba(254, 232, 150, 0.7);
  }
  100% {
    box-shadow: 0 18px 40px rgba(0, 0, 0, 0.65), 0 0 28px rgba(212, 175, 55, 0.95), 0 0 14px rgba(254, 232, 150, 1);
  }
}"""

# Also update swatch item touch action
swatch_old = """.color-swatch-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 6px;
  cursor: pointer;
  padding: 6px 8px;
  border-radius: 10px;
  transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
}"""

swatch_new = """.color-swatch-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 6px;
  cursor: pointer;
  padding: 6px 8px;
  border-radius: 10px;
  transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
  user-select: none;
  -webkit-tap-highlight-color: transparent;
  touch-action: manipulation;
}"""

# Reduced motion additions
reduced_old = """  .attire-photo-card:hover {
    transform: none !important;
  }"""

reduced_new = """  .attire-photo-card:hover {
    transform: none !important;
  }
  .attire-gallery-grid.has-active-filter .attire-photo-card.card-highlighted .photo-frame-inner {
    animation: none !important;
  }
  .attire-gallery-grid.has-active-filter .attire-photo-card {
    transition: none !important;
  }
  .color-swatch-item.swatch-selected {
    transform: none !important;
  }
  .color-swatch-item.swatch-selected .swatch-color-circle {
    transform: none !important;
  }"""

# Normalize newlines for matching
c_lines = css.replace('\r\n', '\n')
if swatch_old in c_lines:
    c_lines = c_lines.replace(swatch_old, swatch_new, 1)
    print("Replaced swatch_old in CSS")
else:
    print("Warning: swatch_old not found in CSS")

if old_css_part in c_lines:
    c_lines = c_lines.replace(old_css_part, new_css_part, 1)
    print("Replaced old_css_part in CSS")
else:
    print("Warning: old_css_part not found in CSS")

if reduced_old in c_lines:
    c_lines = c_lines.replace(reduced_old, reduced_new, 1)
    print("Replaced reduced_old in CSS")
else:
    print("Warning: reduced_old not found in CSS")

with open('css/style.css', 'w', encoding='utf-8', newline='\r\n') as f:
    f.write(c_lines)


# 2. Update js/main.js
with open('js/main.js', 'r', encoding='utf-8') as f:
    js = f.read()

j_lines = js.replace('\r\n', '\n')

old_attire_js = """  const ATTIRE_CONFIG = {
    roses: {
      id: 'roses',
      swatchesContainerId: 'swatchesRoses',
      galleryContainerId: 'galleryRoses',
      title: 'For the 18th Roses',
      role: "Formal Men's Royal Attire Inspiration",
      colors: [
        { name: 'Navy Blue', hex: '#142247', isLight: false },
        { name: 'Black', hex: '#010101', isLight: false },
        { name: 'White (Inner)', hex: '#FDFDFD', isLight: true, note: 'Inner Shirt' },
        { name: 'Brown', hex: '#4A2711', isLight: false },
        { name: 'Dark Grey', hex: '#6C6D72', isLight: false }
      ],
      outfits: [
        { src: 'assets/attire/attire-men-1.png', alt: "Men's Formal Royal Tuxedo Inspiration 1" },
        { src: 'assets/attire/attire-men-2.png', alt: "Men's Formal Royal Tuxedo Inspiration 2" },
        { src: 'assets/attire/attire-men-3.png', alt: "Men's Formal Royal Tuxedo Inspiration 3" },
        { src: 'assets/attire/attire-men-4.png', alt: "Men's Formal Royal Tuxedo Inspiration 4" },
        { src: 'assets/attire/attire-men-5.png', alt: "Men's Formal Royal Tuxedo Inspiration 5" }
      ]
    },
    guests: {
      id: 'guests',
      swatchesContainerId: 'swatchesGuests',
      galleryContainerId: 'galleryGuests',
      title: 'For the Guests',
      role: "Women's Elegant Modern Royal Formalwear & Gowns",
      // Configurable palette: allows toggling colors or adding new ones
      colors: [
        { name: 'Ivory', hex: '#FFF5DC', isLight: true, enabled: true },
        { name: 'Khaki', hex: '#C6B69C', isLight: true, enabled: true },
        { name: 'Plum', hex: '#58233E', isLight: false, enabled: true },
        { name: 'Brown', hex: '#361F11', isLight: false, enabled: true },
        { name: 'Rust', hex: '#BE4B0C', isLight: false, enabled: true },
        // Mustard Yellow included from PDF reference; configurable via enabled flag
        { name: 'Mustard Yellow', hex: '#E3AF01', isLight: false, enabled: true, note: 'PDF Reference Palette' }
      ],
      outfits: [
        { src: 'assets/attire/attire-women-1.png', alt: "Women's Royal Formal Gown Inspiration 1" },
        { src: 'assets/attire/attire-women-2.png', alt: "Women's Royal Formal Gown Inspiration 2" },
        { src: 'assets/attire/attire-women-3.png', alt: "Women's Royal Formal Gown Inspiration 3" },
        { src: 'assets/attire/attire-women-4.png', alt: "Women's Royal Formal Gown Inspiration 4" },
        { src: 'assets/attire/attire-women-5.png', alt: "Women's Royal Formal Gown Inspiration 5" },
        { src: 'assets/attire/attire-women-6.png', alt: "Women's Royal Formal Gown Inspiration 6" }
      ]
    }
  };

  /**
   * Dynamically Populate Royal Attire Swatches & Gallery Cards
   */
  function populateAttireSection() {
    for (const [key, config] of Object.entries(ATTIRE_CONFIG)) {
      // 1. Populate Swatches
      const swatchesBox = document.getElementById(config.swatchesContainerId);
      if (swatchesBox) {
        swatchesBox.innerHTML = '';
        const swatchesFrag = document.createDocumentFragment();

        config.colors.forEach(col => {
          if (col.enabled !== false) {
            const swatchEl = document.createElement('div');
            swatchEl.className = 'color-swatch-item';
            swatchEl.setAttribute('role', 'listitem');
            swatchEl.setAttribute('title', `${col.name} (${col.hex})`);
            swatchEl.setAttribute('tabindex', '0');

            const circle = document.createElement('span');
            circle.className = 'swatch-color-circle';
            circle.style.backgroundColor = col.hex;
            if (col.isLight) {
              circle.classList.add('swatch-light');
            }

            const label = document.createElement('span');
            label.className = 'swatch-color-name';
            label.textContent = col.name;

            swatchEl.appendChild(circle);
            swatchEl.appendChild(label);
            swatchesFrag.appendChild(swatchEl);
          }
        });

        swatchesBox.appendChild(swatchesFrag);
      }

      // 2. Populate Outfits Gallery
      const galleryBox = document.getElementById(config.galleryContainerId);
      if (galleryBox) {
        galleryBox.innerHTML = '';
        const galleryFrag = document.createDocumentFragment();

        config.outfits.forEach(outfit => {
          const cardEl = document.createElement('div');
          cardEl.className = 'attire-photo-card';

          const frameEl = document.createElement('div');
          frameEl.className = 'photo-frame-inner';

          const imgEl = document.createElement('img');
          imgEl.src = outfit.src;
          imgEl.alt = outfit.alt;
          imgEl.className = 'attire-outfit-img';
          imgEl.loading = 'eager';

          frameEl.appendChild(imgEl);
          cardEl.appendChild(frameEl);
          galleryFrag.appendChild(cardEl);
        });

        galleryBox.appendChild(galleryFrag);
      }
    }
  }"""

new_attire_js = """  const ATTIRE_CONFIG = {
    roses: {
      id: 'roses',
      swatchesContainerId: 'swatchesRoses',
      galleryContainerId: 'galleryRoses',
      title: 'For the 18th Roses',
      role: "Formal Men's Royal Attire Inspiration",
      colors: [
        { name: 'Navy Blue', hex: '#142247', isLight: false, matches: [0] },
        { name: 'Black', hex: '#010101', isLight: false, matches: [2, 4] },
        { name: 'White (Inner)', hex: '#FDFDFD', isLight: true, note: 'Inner Shirt', matches: [0, 2, 3] },
        { name: 'Brown', hex: '#4A2711', isLight: false, matches: [3] },
        { name: 'Dark Grey', hex: '#6C6D72', isLight: false, matches: [1] }
      ],
      outfits: [
        { src: 'assets/attire/attire-men-1.png', alt: "Men's Formal Royal Tuxedo Inspiration 1" },
        { src: 'assets/attire/attire-men-2.png', alt: "Men's Formal Royal Tuxedo Inspiration 2" },
        { src: 'assets/attire/attire-men-3.png', alt: "Men's Formal Royal Tuxedo Inspiration 3" },
        { src: 'assets/attire/attire-men-4.png', alt: "Men's Formal Royal Tuxedo Inspiration 4" },
        { src: 'assets/attire/attire-men-5.png', alt: "Men's Formal Royal Tuxedo Inspiration 5" }
      ]
    },
    guests: {
      id: 'guests',
      swatchesContainerId: 'swatchesGuests',
      galleryContainerId: 'galleryGuests',
      title: 'For the Guests',
      role: "Women's Elegant Modern Royal Formalwear & Gowns",
      // Configurable palette: allows toggling colors or adding new ones
      colors: [
        { name: 'Ivory', hex: '#FFF5DC', isLight: true, enabled: true, matches: [1, 4] },
        { name: 'Khaki', hex: '#C6B69C', isLight: true, enabled: true, matches: [0] },
        { name: 'Plum', hex: '#58233E', isLight: false, enabled: true, matches: [5] },
        { name: 'Brown', hex: '#361F11', isLight: false, enabled: true, matches: [4] },
        { name: 'Rust', hex: '#BE4B0C', isLight: false, enabled: true, matches: [3] },
        // Mustard Yellow included from PDF reference; configurable via enabled flag
        { name: 'Mustard Yellow', hex: '#E3AF01', isLight: false, enabled: true, note: 'PDF Reference Palette', matches: [2] }
      ],
      outfits: [
        { src: 'assets/attire/attire-women-1.png', alt: "Women's Royal Formal Gown Inspiration 1" },
        { src: 'assets/attire/attire-women-2.png', alt: "Women's Royal Formal Gown Inspiration 2" },
        { src: 'assets/attire/attire-women-3.png', alt: "Women's Royal Formal Gown Inspiration 3" },
        { src: 'assets/attire/attire-women-4.png', alt: "Women's Royal Formal Gown Inspiration 4" },
        { src: 'assets/attire/attire-women-5.png', alt: "Women's Royal Formal Gown Inspiration 5" },
        { src: 'assets/attire/attire-women-6.png', alt: "Women's Royal Formal Gown Inspiration 6" }
      ]
    }
  };

  /**
   * Dynamically Populate Royal Attire Swatches & Gallery Cards with Interactive Color Selection
   */
  function populateAttireSection() {
    for (const [key, config] of Object.entries(ATTIRE_CONFIG)) {
      const swatchesBox = document.getElementById(config.swatchesContainerId);
      const galleryBox = document.getElementById(config.galleryContainerId);

      // Independent active color selection state for this subpart
      let activeColor = null;

      // 1. Populate Swatches
      if (swatchesBox) {
        swatchesBox.innerHTML = '';
        const swatchesFrag = document.createDocumentFragment();

        config.colors.forEach(col => {
          if (col.enabled !== false) {
            const swatchEl = document.createElement('div');
            swatchEl.className = 'color-swatch-item';
            swatchEl.setAttribute('role', 'button');
            swatchEl.setAttribute('aria-pressed', 'false');
            swatchEl.setAttribute('aria-label', `Color palette option: ${col.name}`);
            swatchEl.setAttribute('title', `${col.name} (${col.hex})`);
            swatchEl.setAttribute('tabindex', '0');

            const circle = document.createElement('span');
            circle.className = 'swatch-color-circle';
            circle.style.backgroundColor = col.hex;
            if (col.isLight) {
              circle.classList.add('swatch-light');
            }

            const label = document.createElement('span');
            label.className = 'swatch-color-name';
            label.textContent = col.name;

            swatchEl.appendChild(circle);
            swatchEl.appendChild(label);

            // Handler for color selection
            const handleSelect = (e) => {
              if (e) e.preventDefault();
              applyColorFilter(col, swatchEl);
            };

            swatchEl.addEventListener('click', handleSelect);
            swatchEl.addEventListener('keydown', (e) => {
              if (e.key === 'Enter' || e.key === ' ') {
                handleSelect(e);
              }
            });

            swatchesFrag.appendChild(swatchEl);
          }
        });

        swatchesBox.appendChild(swatchesFrag);
      }

      // 2. Populate Outfits Gallery
      if (galleryBox) {
        galleryBox.innerHTML = '';
        const galleryFrag = document.createDocumentFragment();

        config.outfits.forEach((outfit, index) => {
          const cardEl = document.createElement('div');
          cardEl.className = 'attire-photo-card';
          cardEl.dataset.outfitIndex = index;

          const frameEl = document.createElement('div');
          frameEl.className = 'photo-frame-inner';

          const imgEl = document.createElement('img');
          imgEl.src = outfit.src;
          imgEl.alt = outfit.alt;
          imgEl.className = 'attire-outfit-img';
          imgEl.loading = 'eager';

          frameEl.appendChild(imgEl);
          cardEl.appendChild(frameEl);
          galleryFrag.appendChild(cardEl);
        });

        galleryBox.appendChild(galleryFrag);
      }

      // 3. Independent Color Filter Logic for this Subpart
      function applyColorFilter(colorObj, clickedSwatchEl) {
        if (!swatchesBox || !galleryBox) return;

        const allSwatches = swatchesBox.querySelectorAll('.color-swatch-item');
        const allCards = galleryBox.querySelectorAll('.attire-photo-card');

        // Toggle off if already selected
        if (activeColor === colorObj.name) {
          activeColor = null;
          allSwatches.forEach(sw => {
            sw.classList.remove('swatch-selected');
            sw.setAttribute('aria-pressed', 'false');
          });
          galleryBox.classList.remove('has-active-filter');
          allCards.forEach(card => {
            card.classList.remove('card-highlighted', 'card-dimmed');
          });
          return;
        }

        const matches = Array.isArray(colorObj.matches) ? colorObj.matches : [];

        // If a color does not have a matching outfit image, keep images unchanged and do not show an incorrect match
        if (matches.length === 0) {
          activeColor = colorObj.name;
          allSwatches.forEach(sw => {
            const isCurrent = (sw === clickedSwatchEl);
            sw.classList.toggle('swatch-selected', isCurrent);
            sw.setAttribute('aria-pressed', isCurrent ? 'true' : 'false');
          });
          galleryBox.classList.remove('has-active-filter');
          allCards.forEach(card => {
            card.classList.remove('card-highlighted', 'card-dimmed');
          });
          return;
        }

        // Apply highlight and dimming
        activeColor = colorObj.name;
        allSwatches.forEach(sw => {
          const isCurrent = (sw === clickedSwatchEl);
          sw.classList.toggle('swatch-selected', isCurrent);
          sw.setAttribute('aria-pressed', isCurrent ? 'true' : 'false');
        });

        galleryBox.classList.add('has-active-filter');
        allCards.forEach((card, idx) => {
          if (matches.includes(idx)) {
            card.classList.add('card-highlighted');
            card.classList.remove('card-dimmed');
          } else {
            card.classList.remove('card-highlighted');
            card.classList.add('card-dimmed');
          }
        });
      }
    }
  }"""

if old_attire_js in j_lines:
    j_lines = j_lines.replace(old_attire_js, new_attire_js, 1)
    print("Replaced attire code in js/main.js")
else:
    print("Warning: old_attire_js not found in js/main.js")

with open('js/main.js', 'w', encoding='utf-8', newline='\r\n') as f:
    f.write(j_lines)

print("Update script completed successfully.")
