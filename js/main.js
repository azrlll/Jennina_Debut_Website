/**
 * Jennina's 18th Birthday Debut Royal Invitation
 * Theme: Royal Emerald Green, Gold & Cream — Enchanted Garden
 * Subtitle: "A Decade and Eight"
 * Phase 1: Interactive Royal Opening & Revealed Golden Framed Invitation
 */

(function () {
  'use strict';

  // Centralized Event Configuration (defined in js/config.js)
  const CONFIG = window.DEBUT_CONFIG || {};
  const EVENT_CFG = CONFIG.event || {};
  const VENUE_CFG = CONFIG.venue || {};
  const RSVP_CFG = CONFIG.rsvp || {};
  const MUSIC_CFG = CONFIG.music || {};
  const CELEBRANT_CFG = CONFIG.celebrant || {};

  /**
   * Populate event details, venue, RSVP copy, and footer from centralized config
   */
  function applyEventConfig() {
    const officialImg = document.getElementById('officialInvitationImg');
    if (officialImg && EVENT_CFG.weekdayTitle && EVENT_CFG.dateFormatted && EVENT_CFG.timeDisplay && VENUE_CFG.name) {
      officialImg.alt = `${CELEBRANT_CFG.name || 'Jennina'} Turns ${CELEBRANT_CFG.age || 18} - Official Debut Invitation - ${EVENT_CFG.weekdayTitle}, ${EVENT_CFG.dateFormatted} at ${EVENT_CFG.timeDisplay} at ${VENUE_CFG.name} (${VENUE_CFG.hall || ''})`;
    }

    const saveDateHeroBlock = document.getElementById('saveDateHeroBlock');
    if (saveDateHeroBlock && EVENT_CFG.dateFormatted && EVENT_CFG.weekdayTitle && EVENT_CFG.timeDisplay) {
      saveDateHeroBlock.setAttribute('aria-label', `Celebration date: ${EVENT_CFG.dateFormatted}, ${EVENT_CFG.weekdayTitle}, ${EVENT_CFG.timeDisplay}`);
    }

    const saveDateFull = document.getElementById('saveDateFull');
    if (saveDateFull && EVENT_CFG.dateDisplay) saveDateFull.textContent = EVENT_CFG.dateDisplay;

    const saveDateDay = document.getElementById('saveDateDay');
    if (saveDateDay && EVENT_CFG.weekday) saveDateDay.textContent = EVENT_CFG.weekday;

    const saveDateTime = document.getElementById('saveDateTime');
    if (saveDateTime && EVENT_CFG.timeDisplay) saveDateTime.textContent = EVENT_CFG.timeDisplay;

    const countdownCaption = document.getElementById('countdownTargetCaption');
    if (countdownCaption && EVENT_CFG.dateFormatted && EVENT_CFG.timeDisplay) {
      const tz = EVENT_CFG.timezoneLabel ? ` (${EVENT_CFG.timezoneLabel})` : '';
      countdownCaption.textContent = `${EVENT_CFG.dateFormatted} • ${EVENT_CFG.timeDisplay}${tz}`;
    }

    const calYear = document.getElementById('calendarYearLabel');
    if (calYear && EVENT_CFG.year) calYear.textContent = String(EVENT_CFG.year);

    const calMonth = document.getElementById('calendarMonthTitle');
    if (calMonth && EVENT_CFG.month) calMonth.textContent = EVENT_CFG.month;

    const calLegend = document.getElementById('calendarLegendText');
    if (calLegend && EVENT_CFG.weekdayTitle && EVENT_CFG.month && EVENT_CFG.day) {
      calLegend.textContent = `${EVENT_CFG.weekdayTitle}, ${EVENT_CFG.month} ${EVENT_CFG.day} • ${CELEBRANT_CFG.name || 'Jennina'}'s ${CELEBRANT_CFG.age || 18}th Birthday Celebration`;
    }

    const venueName = document.getElementById('venueName');
    if (venueName && VENUE_CFG.name) venueName.textContent = VENUE_CFG.name;

    const venueHall = document.getElementById('venueHall');
    if (venueHall && VENUE_CFG.hall) venueHall.textContent = VENUE_CFG.hall;

    const venueAddress = document.getElementById('venueAddress');
    if (venueAddress && VENUE_CFG.addressLine1 && VENUE_CFG.addressLine2) {
      venueAddress.innerHTML = `${VENUE_CFG.addressLine1}<br>${VENUE_CFG.addressLine2}`;
    }

    const venueLandmark = document.getElementById('venueLandmark');
    if (venueLandmark && VENUE_CFG.landmark) venueLandmark.textContent = VENUE_CFG.landmark;

    const btnViewLocation = document.getElementById('btnViewLocation');
    if (btnViewLocation && VENUE_CFG.mapsUrl) {
      btnViewLocation.href = VENUE_CFG.mapsUrl;
      if (VENUE_CFG.name) {
        btnViewLocation.setAttribute('aria-label', `View location of ${VENUE_CFG.name} on Google Maps`);
      }
    }

    const reminderPunctuality = document.getElementById('reminderPunctualityDesc');
    if (reminderPunctuality && EVENT_CFG.timeDisplay) {
      reminderPunctuality.textContent = `Kindly arrive before ${EVENT_CFG.timeDisplay} for registration & seating.`;
    }

    const rsvpMainMessage = document.getElementById('rsvpMainMessage');
    if (rsvpMainMessage && RSVP_CFG.deadline) {
      rsvpMainMessage.textContent = `We have reserved seats for you. Hope to see you on my birthday. Kindly confirm on or before ${RSVP_CFG.deadline} by replying through Messenger or our website.`;
    }

    const rsvpDeadlineText = document.getElementById('rsvpDeadlineText');
    if (rsvpDeadlineText && RSVP_CFG.deadline) {
      rsvpDeadlineText.textContent = `Kindly Confirm on or Before ${RSVP_CFG.deadline}`;
    }

    const rsvpPolicyNotice = document.getElementById('rsvpPolicyNotice');
    if (rsvpPolicyNotice && RSVP_CFG.policyNotice) {
      rsvpPolicyNotice.textContent = RSVP_CFG.policyNotice;
    }

    const footerMonogram = document.getElementById('footerMonogram');
    if (footerMonogram && CELEBRANT_CFG.monogram) footerMonogram.textContent = CELEBRANT_CFG.monogram;

    const footerTagline = document.getElementById('footerTagline');
    if (footerTagline && EVENT_CFG.dateFormatted) {
      footerTagline.textContent = `${EVENT_CFG.dateFormatted} • An Enchanted Royal Debut`;
    }
  }

  // DOM Elements
  const body = document.body;
  const scrollTrigger = document.getElementById('scrollTrigger');
  const openingScene = document.getElementById('openingScene');
  const revealedScene = document.getElementById('revealedScene');
  const btnReplay = document.getElementById('btnReplay');
  const srAnnounce = document.getElementById('srAnnounce');
  const sparkleCanvas = document.getElementById('sparkleCanvas');

  // Check user motion preference
  const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // State
  let isOpening = false;
  let isOpen = false;

  /**
   * Screen reader announcer
   */
  function announce(message) {
    if (srAnnounce) {
      srAnnounce.textContent = '';
      setTimeout(() => {
        srAnnounce.textContent = message;
      }, 50);
    }
  }

  /**
   * Trigger Royal Scroll Opening
   */
  function openInvitation() {
    if (isOpening || isOpen) return;
    isOpening = true;

    // Accessibility
    scrollTrigger.setAttribute('aria-expanded', 'true');
    announce("Opening Jennina's royal invitation...");

    // Get seal position for sparkling burst
    const sealElem = scrollTrigger.querySelector('.wax-seal');
    if (sealElem && particleSystem) {
      const rect = sealElem.getBoundingClientRect();
      const x = rect.left + rect.width / 2;
      const y = rect.top + rect.height / 2;
      particleSystem.createBurst(x, y, 45);
    }

    if (prefersReducedMotion) {
      // Instant switch for reduced motion
      body.classList.add('invitation-open');
      openingScene.setAttribute('aria-hidden', 'true');
      revealedScene.setAttribute('aria-hidden', 'false');
      isOpen = true;
      isOpening = false;
      playBackgroundMusic();
      announce("Jennina's 18th Birthday invitation is now displayed.");
      btnReplay.focus();
      return;
    }

    // Play background music (Waltz No. 2 by Dmitri Shostakovich)
    playBackgroundMusic();

    // Step 1: Start unrolling and curtain parting
    body.classList.add('scroll-opening');

    // Step 2: Complete unroll and reveal the golden framed card
    setTimeout(() => {
      body.classList.remove('scroll-opening');
      body.classList.add('invitation-open');
      openingScene.setAttribute('aria-hidden', 'true');
      revealedScene.setAttribute('aria-hidden', 'false');
      isOpen = true;
      isOpening = false;

      // Focus replay button for keyboard flow
      if (btnReplay) {
        btnReplay.focus();
      }

      announce("Jennina's 18th Birthday invitation revealed inside a golden baroque frame.");
    }, 900);
  }

  /**
   * Replay / Close Scroll Interaction
   */
  function closeInvitation() {
    if (isOpening || !isOpen) return;

    if (prefersReducedMotion) {
      body.classList.remove('invitation-open');
      openingScene.setAttribute('aria-hidden', 'false');
      revealedScene.setAttribute('aria-hidden', 'true');
      scrollTrigger.setAttribute('aria-expanded', 'false');
      isOpen = false;
      scrollTrigger.focus();
      announce("Invitation scroll closed. Ready to open again.");
      return;
    }

    // Fade out revealed scene smoothly
    revealedScene.style.opacity = '0';
    revealedScene.style.transform = 'scale(0.92)';

    setTimeout(() => {
      body.classList.remove('invitation-open');
      revealedScene.style.opacity = '';
      revealedScene.style.transform = '';
      openingScene.setAttribute('aria-hidden', 'false');
      revealedScene.setAttribute('aria-hidden', 'true');
      scrollTrigger.setAttribute('aria-expanded', 'false');
      isOpen = false;

      // Reset scroll trigger focus
      scrollTrigger.focus();
      announce("Invitation scroll closed. Ready to open again.");
    }, 400);
  }

  /* ------------------------------------------------------------------------
     EVENT LISTENERS (Keyboard & Mouse / Touch)
     ------------------------------------------------------------------------ */
  // Click / Tap on Scroll
  scrollTrigger.addEventListener('click', (e) => {
    e.preventDefault();
    openInvitation();
  });

  // Keyboard accessibility: Enter or Space triggers scroll open
  scrollTrigger.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' || e.key === ' ') {
      e.preventDefault();
      openInvitation();
    }
  });

  // Replay Button Click
  if (btnReplay) {
    btnReplay.addEventListener('click', (e) => {
      e.preventDefault();
      closeInvitation();
    });

    btnReplay.addEventListener('keydown', (e) => {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        closeInvitation();
      }
    });
  }

  /* ------------------------------------------------------------------------
     LIGHTWEIGHT GOLD PARTICLES & ENCHANTED FIREFLIES SYSTEM
     ------------------------------------------------------------------------ */
  class ParticleSystem {
    constructor(canvas) {
      this.canvas = canvas;
      this.ctx = canvas.getContext('2d');
      this.particles = [];
      this.burstParticles = [];
      this.width = window.innerWidth;
      this.height = window.innerHeight;
      this.animationId = null;
      this.maxParticles = window.innerWidth < 768 ? 35 : 65;

      this.init();
    }

    init() {
      this.resize();
      window.addEventListener('resize', () => this.resize(), { passive: true });

      // Create ambient floating gold dust & fireflies
      for (let i = 0; i < this.maxParticles; i++) {
        this.particles.push(this.createParticle(true));
      }

      this.start();
    }

    resize() {
      this.width = window.innerWidth;
      this.height = window.innerHeight;
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      this.canvas.width = this.width * dpr;
      this.canvas.height = this.height * dpr;
      this.ctx.scale(dpr, dpr);
    }

    createParticle(randomY = false) {
      const isFirefly = Math.random() < 0.25;
      return {
        x: Math.random() * this.width,
        y: randomY ? Math.random() * this.height : this.height + 10,
        radius: isFirefly ? Math.random() * 2.2 + 1.2 : Math.random() * 1.5 + 0.6,
        color: isFirefly ? '#FFE899' : (Math.random() > 0.4 ? '#D4AF37' : '#F8F1DF'),
        speedY: -(Math.random() * 0.45 + 0.15),
        speedX: (Math.random() - 0.5) * 0.35,
        alpha: Math.random() * 0.6 + 0.2,
        alphaSpeed: (Math.random() * 0.015 + 0.005) * (Math.random() > 0.5 ? 1 : -1),
        maxAlpha: isFirefly ? 0.85 : 0.65,
        minAlpha: 0.1,
        wobble: Math.random() * Math.PI * 2,
        wobbleSpeed: Math.random() * 0.02 + 0.01,
        isFirefly: isFirefly
      };
    }

    createBurst(originX, originY, count = 40) {
      if (prefersReducedMotion) return;
      for (let i = 0; i < count; i++) {
        const angle = Math.random() * Math.PI * 2;
        const speed = Math.random() * 5.5 + 1.5;
        this.burstParticles.push({
          x: originX,
          y: originY,
          vx: Math.cos(angle) * speed,
          vy: Math.sin(angle) * speed - 1.2,
          radius: Math.random() * 2.8 + 1,
          color: Math.random() > 0.3 ? '#FFF2C6' : '#D4AF37',
          alpha: 1,
          decay: Math.random() * 0.025 + 0.015,
          gravity: 0.08
        });
      }
    }

    start() {
      if (prefersReducedMotion) return;

      const animate = () => {
        this.update();
        this.draw();
        this.animationId = requestAnimationFrame(animate);
      };
      this.animationId = requestAnimationFrame(animate);
    }

    stop() {
      if (this.animationId) {
        cancelAnimationFrame(this.animationId);
        this.animationId = null;
      }
    }

    update() {
      // Update ambient particles
      for (let i = 0; i < this.particles.length; i++) {
        const p = this.particles[i];
        p.wobble += p.wobbleSpeed;
        p.x += p.speedX + Math.sin(p.wobble) * 0.35;
        p.y += p.speedY;

        p.alpha += p.alphaSpeed;
        if (p.alpha > p.maxAlpha || p.alpha < p.minAlpha) {
          p.alphaSpeed = -p.alphaSpeed;
        }

        // Reset when out of top or bounds
        if (p.y < -15 || p.x < -20 || p.x > this.width + 20) {
          this.particles[i] = this.createParticle(false);
        }
      }

      // Update burst particles
      for (let i = this.burstParticles.length - 1; i >= 0; i--) {
        const bp = this.burstParticles[i];
        bp.x += bp.vx;
        bp.y += bp.vy;
        bp.vy += bp.gravity;
        bp.vx *= 0.98;
        bp.alpha -= bp.decay;

        if (bp.alpha <= 0) {
          this.burstParticles.splice(i, 1);
        }
      }
    }

    draw() {
      this.ctx.clearRect(0, 0, this.width, this.height);

      // Draw ambient particles
      for (let i = 0; i < this.particles.length; i++) {
        const p = this.particles[i];
        this.ctx.save();
        this.ctx.globalAlpha = Math.max(0, Math.min(1, p.alpha));
        this.ctx.fillStyle = p.color;

        if (p.isFirefly) {
          this.ctx.shadowBlur = 8;
          this.ctx.shadowColor = 'rgba(255, 230, 150, 0.8)';
        }

        this.ctx.beginPath();
        this.ctx.arc(p.x, p.y, p.radius, 0, Math.PI * 2);
        this.ctx.fill();
        this.ctx.restore();
      }

      // Draw burst particles
      for (let i = 0; i < this.burstParticles.length; i++) {
        const bp = this.burstParticles[i];
        this.ctx.save();
        this.ctx.globalAlpha = Math.max(0, bp.alpha);
        this.ctx.fillStyle = bp.color;
        this.ctx.shadowBlur = 10;
        this.ctx.shadowColor = 'rgba(212, 175, 55, 0.9)';
        this.ctx.beginPath();
        this.ctx.arc(bp.x, bp.y, bp.radius, 0, Math.PI * 2);
        this.ctx.fill();
        this.ctx.restore();
      }
    }
  }

  // Initialize particle system if canvas exists
  let particleSystem = null;
  if (sparkleCanvas && !prefersReducedMotion) {
    particleSystem = new ParticleSystem(sparkleCanvas);
  }

  // Pause particles when tab is hidden to conserve performance
  document.addEventListener('visibilitychange', () => {
    if (particleSystem) {
      if (document.hidden) {
        particleSystem.stop();
      } else {
        particleSystem.start();
      }
    }
  });

  /* ------------------------------------------------------------------------
     PHASE 2: LIVE ROYAL COUNTDOWN TIMER
     Target: February 5, 2027 at 4:30 PM Asia/Manila (UTC+08:00)
     ------------------------------------------------------------------------ */
  const countDays = document.getElementById('countDays');
  const countHours = document.getElementById('countHours');
  const countMinutes = document.getElementById('countMinutes');
  const countSeconds = document.getElementById('countSeconds');
  const countdownGrid = document.getElementById('countdownGrid');
  const countdownArrived = document.getElementById('countdownArrived');

  // Exact target timestamp loaded from centralized config (js/config.js)
  const TARGET_DATE = new Date(EVENT_CFG.isoDateTime || '2027-02-05T16:30:00+08:00').getTime();

  function updateDigit(element, newValue) {
    if (!element) return;
    const formatted = String(newValue).padStart(2, '0');
    if (element.textContent !== formatted) {
      element.textContent = formatted;
      if (!prefersReducedMotion) {
        element.classList.remove('digit-tick');
        void element.offsetWidth; // Trigger reflow for smooth transition
        element.classList.add('digit-tick');
      }
    }
  }

  function updateCountdown() {
    const now = Date.now();
    const distance = TARGET_DATE - now;

    // Do not show negative countdown values
    if (distance <= 0) {
      if (countDays) countDays.textContent = '00';
      if (countHours) countHours.textContent = '00';
      if (countMinutes) countMinutes.textContent = '00';
      if (countSeconds) countSeconds.textContent = '00';

      if (countdownGrid) countdownGrid.style.display = 'none';
      if (countdownArrived) countdownArrived.style.display = 'flex';
      return;
    }

    const msInSecond = 1000;
    const msInMinute = msInSecond * 60;
    const msInHour = msInMinute * 60;
    const msInDay = msInHour * 24;

    const days = Math.floor(distance / msInDay);
    const hours = Math.floor((distance % msInDay) / msInHour);
    const minutes = Math.floor((distance % msInHour) / msInMinute);
    const seconds = Math.floor((distance % msInMinute) / msInSecond);

    updateDigit(countDays, days);
    updateDigit(countHours, hours);
    updateDigit(countMinutes, minutes);
    updateDigit(countSeconds, seconds);
  }

  // Initial immediate calculation & 1-second interval loop
  updateCountdown();
  setInterval(updateCountdown, 1000);

  /* ------------------------------------------------------------------------
     PHASE 3: 18 TRADITIONS PROGRAM DATA & DYNAMIC RENDERING
     Loaded from centralized configuration (js/config.js)
     ------------------------------------------------------------------------ */
  const TRADITIONS_REGISTRY = CONFIG.traditions || {};

  /**
   * Validate that all traditions contain exactly 18 honorees
   */
  function validateTraditionsRegistry(registry) {
    let allValid = true;
    for (const [key, item] of Object.entries(registry)) {
      const count = Array.isArray(item.names) ? item.names.length : 0;
      if (count !== 18) {
        console.error(`[VALIDATION ERROR] ${item.title} contains ${count} names; expected exactly 18.`);
        allValid = false;
      } else {
        console.log(`[PASS] Validated ${item.title}: exactly 18 honorees confirmed.`);
      }
    }
    return allValid;
  }

  /**
   * Dynamically populate the 4 program lists into the DOM
   */
  function populateTraditionLists() {
    validateTraditionsRegistry(TRADITIONS_REGISTRY);

    for (const [key, item] of Object.entries(TRADITIONS_REGISTRY)) {
      const listElement = document.getElementById(item.containerId);
      if (!listElement) continue;

      listElement.innerHTML = '';
      const fragment = document.createDocumentFragment();

      item.names.forEach((name, index) => {
        const li = document.createElement('li');
        li.className = 'entourage-item';

        const indexBadge = document.createElement('span');
        indexBadge.className = 'entourage-index';
        indexBadge.textContent = String(index + 1).padStart(2, '0');
        indexBadge.setAttribute('aria-hidden', 'true');

        const nameSpan = document.createElement('span');
        nameSpan.className = 'entourage-name';
        nameSpan.textContent = name;

        li.appendChild(indexBadge);
        li.appendChild(nameSpan);
        fragment.appendChild(li);
      });

      listElement.appendChild(fragment);
    }
  }

  /**
   * Accessible Tab Switching for Mobile Viewports
   */
  function initMobileTraditionTabs() {
    const tabConfigs = [
      {
        tabs: ['tabRoses', 'tabCandles'],
        panels: ['panelRoses', 'panelCandles']
      },
      {
        tabs: ['tabBlueBills', 'tabShots'],
        panels: ['panelBlueBills', 'panelShots']
      }
    ];

    tabConfigs.forEach(config => {
      const tabElements = config.tabs.map(id => document.getElementById(id)).filter(Boolean);
      const panelElements = config.panels.map(id => document.getElementById(id)).filter(Boolean);

      tabElements.forEach((tabBtn, index) => {
        function activateTab() {
          tabElements.forEach((btn, i) => {
            const isActive = i === index;
            btn.classList.toggle('active', isActive);
            btn.setAttribute('aria-selected', isActive ? 'true' : 'false');
            btn.setAttribute('tabindex', isActive ? '0' : '-1');
          });

          panelElements.forEach((panel, i) => {
            const isActive = i === index;
            panel.classList.toggle('panel-active', isActive);
            if (window.innerWidth < 768) {
              panel.setAttribute('aria-hidden', isActive ? 'false' : 'true');
            }
          });
        }

        tabBtn.addEventListener('click', activateTab);

        tabBtn.addEventListener('keydown', (e) => {
          let targetIndex = null;
          if (e.key === 'ArrowRight' || e.key === 'ArrowDown') {
            targetIndex = (index + 1) % tabElements.length;
          } else if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') {
            targetIndex = (index - 1 + tabElements.length) % tabElements.length;
          } else if (e.key === 'Home') {
            targetIndex = 0;
          } else if (e.key === 'End') {
            targetIndex = tabElements.length - 1;
          }

          if (targetIndex !== null) {
            e.preventDefault();
            tabElements[targetIndex].focus();
            tabElements[targetIndex].click();
          }
        });
      });
    });

    // Handle screen resize to reset aria-hidden on desktop
    function handleResize() {
      const isDesktop = window.innerWidth >= 768;
      ['panelRoses', 'panelCandles', 'panelBlueBills', 'panelShots'].forEach(id => {
        const el = document.getElementById(id);
        if (el) {
          if (isDesktop) {
            el.removeAttribute('aria-hidden');
          } else {
            el.setAttribute('aria-hidden', el.classList.contains('panel-active') ? 'false' : 'true');
          }
        }
      });
    }

    window.addEventListener('resize', handleResize);
    handleResize();
  }

  /* ------------------------------------------------------------------------
     PHASE 4: ROYAL ATTIRE, COLOR PALETTES & GALLERIES CONFIGURATION
     Loaded from centralized configuration (js/config.js)
     ------------------------------------------------------------------------ */
  const ATTIRE_CONFIG = CONFIG.attire || {};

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
  }

  /**
   * Unified Viewport Intersection Observer for all Luxury Sections
   */
  function initSectionObserver() {
    const animatedSections = document.querySelectorAll('.royal-section');
    if (!animatedSections.length) return;

    if (prefersReducedMotion || !('IntersectionObserver' in window)) {
      animatedSections.forEach(sec => sec.classList.add('is-visible'));
      return;
    }

    const observer = new IntersectionObserver((entries, obs) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          obs.unobserve(entry.target);
        }
      });
    }, {
      threshold: 0.10,
      rootMargin: '0px 0px -40px 0px'
    });

    animatedSections.forEach(sec => observer.observe(sec));
  }


  // ==========================================================================
  // PHASE 5: SECTION 10 — ZITE RSVP INTEGRATION
  // Primary Reference: Page 6 of DEBUT INVITATION.pdf
  // ==========================================================================

  /**
   * Official Zite RSVP Configuration
   * ---------------------------------
   * The RSVP system is being hosted separately using Zite.
   * Paste the official published Zite RSVP website URL below when available.
   *
   * IMPORTANT:
   * Do NOT use the editor link (e.g., https://app.zite.com/editor/oinyLbhrWgus/edit/gXFa)
   * as the destination. The system will detect and reject editor links.
   *
   * Example of a valid published link: "https://jennina18thdebut.zite.site"
   */
  const RSVP_URL = typeof RSVP_CFG.url === 'string' ? RSVP_CFG.url : "";

  /**
   * Optional Facebook Messenger RSVP Configuration (loaded from js/config.js)
   */
  const MESSENGER_URL = typeof RSVP_CFG.messengerUrl === 'string' ? RSVP_CFG.messengerUrl : "";

  /**
   * Detects whether a given URL is an internal Zite editor/admin link
   */
  function isZiteEditorUrl(url) {
    if (!url || typeof url !== 'string') return false;
    const lower = url.trim().toLowerCase();
    return lower.includes('zite.com/editor') || lower.includes('/edit/') || lower.includes('editor.zite');
  }

  /**
   * Initializes and manages the Zite RSVP and Messenger integration
   * Supports optional parameter overrides for testability without mutating source constants.
   */
  function initRsvpIntegration(customRsvpUrl, customMessengerUrl) {
    const btnZite = document.getElementById('btnZiteRsvp');
    const lblZite = document.getElementById('lblZiteRsvp');
    const btnMessenger = document.getElementById('btnMessengerRsvp');
    const statusNote = document.getElementById('rsvpStatusNote');

    if (!btnZite) return;

    // Determine effective URLs (passed arguments take precedence for testing)
    const effectiveRsvpUrl = typeof customRsvpUrl !== 'undefined' ? customRsvpUrl : RSVP_URL;
    const effectiveMessengerUrl = typeof customMessengerUrl !== 'undefined' ? customMessengerUrl : MESSENGER_URL;

    const trimmedRsvp = (effectiveRsvpUrl || '').trim();
    const isEditor = isZiteEditorUrl(trimmedRsvp);
    const hasValidPublishedUrl = Boolean(trimmedRsvp && !isEditor);

    // Remove any previously attached click listener by cloning or direct property assignment
    btnZite.onclick = null;

    if (hasValidPublishedUrl) {
      // ----------------------------------------------------------------------
      // ACTIVATED STATE: Valid Published Zite RSVP URL
      // ----------------------------------------------------------------------
      btnZite.href = trimmedRsvp;
      btnZite.target = "_blank";
      btnZite.rel = "noopener noreferrer";
      btnZite.classList.remove('btn-disabled');
      btnZite.removeAttribute('aria-disabled');
      btnZite.setAttribute('title', 'Open the official RSVP form in a new tab');
      if (lblZite) lblZite.textContent = "Confirm Your Attendance";

      if (statusNote) {
        statusNote.textContent = "You will be safely redirected to our official RSVP page.";
        statusNote.className = "rsvp-status-note status-active";
      }
    } else {
      // ----------------------------------------------------------------------
      // DISABLED STATE: Empty URL or Disallowed Editor URL
      // ----------------------------------------------------------------------
      btnZite.href = "javascript:void(0);";
      btnZite.removeAttribute('target');
      btnZite.removeAttribute('rel');
      btnZite.classList.add('btn-disabled');
      btnZite.setAttribute('aria-disabled', 'true');
      btnZite.setAttribute('title', 'RSVP form link will be available soon');
      if (lblZite) lblZite.textContent = "RSVP Link Coming Soon";

      if (isEditor) {
        console.warn("[Zite RSVP Integration] The configured URL is an editor link ('" + trimmedRsvp + "') which is not accessible to guests. Please configure the published Zite RSVP URL.");
        if (statusNote) {
          statusNote.textContent = "RSVP link is currently being prepared. Kindly check back shortly!";
          statusNote.className = "rsvp-status-note status-pending";
        }
      } else {
        if (statusNote) {
          statusNote.textContent = "The official RSVP page will open here soon. Kindly check back shortly!";
          statusNote.className = "rsvp-status-note status-pending";
        }
      }

      // Safe click interceptor: Prevents navigation and courteously informs the guest
      btnZite.onclick = function (e) {
        e.preventDefault();
        if (statusNote) {
          statusNote.textContent = "The official RSVP link is being finalized. Kindly check back shortly!";
          statusNote.className = "rsvp-status-note status-pending";
        }
        announce("The official RSVP link is coming soon. Please check back shortly.");
      };
    }

    // ------------------------------------------------------------------------
    // OPTIONAL MESSENGER RSVP INTEGRATION
    // ------------------------------------------------------------------------
    if (btnMessenger) {
      const trimmedMessenger = (effectiveMessengerUrl || '').trim();
      if (trimmedMessenger) {
        btnMessenger.href = trimmedMessenger;
        btnMessenger.target = "_blank";
        btnMessenger.rel = "noopener noreferrer";
        btnMessenger.style.display = "inline-flex";
      } else {
        btnMessenger.style.display = "none";
        btnMessenger.removeAttribute('href');
      }
    }
  }

  // Expose test helper on window for automated verification without modifying source
  window.__setRsvpUrlsForTesting = function (ziteUrl, messengerUrl) {
    initRsvpIntegration(ziteUrl, messengerUrl);
  };

  /* ------------------------------------------------------------------------
     PHASE 6: ROYAL BACKGROUND MUSIC CONTROLLER
     Loaded from centralized configuration (js/config.js)
     ------------------------------------------------------------------------ */
  const bgMusic = document.getElementById('bgMusic');
  const musicToggleBtn = document.getElementById('musicToggleBtn');
  const MUSIC_TITLE = MUSIC_CFG.title || 'Background Music';
  const MUSIC_VOLUME = typeof MUSIC_CFG.volume === 'number' ? MUSIC_CFG.volume : 1.0;
  let isMusicPlaying = false;
  let userManuallyPaused = false;

  function initBackgroundMusic() {
    if (!bgMusic || !musicToggleBtn) return;

    if (MUSIC_CFG.src && bgMusic.getAttribute('src') !== MUSIC_CFG.src) {
      bgMusic.setAttribute('src', MUSIC_CFG.src);
      const sourceEl = bgMusic.querySelector('source');
      if (sourceEl) sourceEl.setAttribute('src', MUSIC_CFG.src);
      bgMusic.load();
    }

    // Set configured volume and loop
    bgMusic.volume = MUSIC_VOLUME;
    bgMusic.loop = MUSIC_CFG.loop !== false;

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
    bgMusic.volume = 1.0;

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
            bgMusic.volume = 1.0;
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
    bgMusic.volume = 1.0;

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
      musicToggleBtn.setAttribute('title', `Pause background music (${MUSIC_TITLE})`);
      musicToggleBtn.setAttribute('aria-label', `Pause background music (${MUSIC_TITLE})`);
    } else {
      musicToggleBtn.classList.remove('is-playing');
      musicToggleBtn.setAttribute('aria-pressed', 'false');
      musicToggleBtn.setAttribute('title', `Play background music (${MUSIC_TITLE})`);
      musicToggleBtn.setAttribute('aria-label', `Play background music (${MUSIC_TITLE})`);
    }
  }

  /**
   * Royal Portrait Gallery (Populated from js/config.js)
   * Staggered Baroque Rectangular & Oval Gold Frames with Tap-to-Enlarge
   */
  let openLightboxImage = null;

  function populateRoyalGallery() {
    const galleryCfg = CONFIG.gallery;
    const colLeft = document.getElementById('galleryColLeft');
    const colRight = document.getElementById('galleryColRight');
    if (!galleryCfg || !Array.isArray(galleryCfg.photos) || !colLeft || !colRight) return;

    const kickerEl = document.getElementById('galleryKicker');
    const titleEl = document.getElementById('galleryTitle');
    const subtitleEl = document.getElementById('gallerySubtitle');
    if (kickerEl && galleryCfg.kicker) kickerEl.textContent = galleryCfg.kicker;
    if (titleEl && galleryCfg.title) titleEl.textContent = galleryCfg.title;
    if (subtitleEl && galleryCfg.subtitle) subtitleEl.textContent = galleryCfg.subtitle;

    colLeft.innerHTML = '';
    colRight.innerHTML = '';

    const leftFrag = document.createDocumentFragment();
    const rightFrag = document.createDocumentFragment();

    galleryCfg.photos.forEach((photo, idx) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'gallery-frame-item';
      btn.setAttribute('aria-label', `View full-size portrait: ${photo.alt || `Portrait ${idx + 1}`}`);

      const picture = document.createElement('picture');
      if (photo.src && photo.src.endsWith('.webp')) {
        const source = document.createElement('source');
        source.srcset = photo.src;
        source.type = 'image/webp';
        picture.appendChild(source);
      }

      const img = document.createElement('img');
      img.src = photo.fallback || photo.src;
      img.alt = photo.alt || `Jennina Portrait ${idx + 1}`;
      img.className = 'gallery-portrait-img';
      img.loading = 'eager';
      img.decoding = 'async';
      if (photo.objectPosition) {
        img.style.objectPosition = photo.objectPosition;
      }
      picture.appendChild(img);

      if (photo.frame === 'oval') {
        const ovalWrap = document.createElement('div');
        ovalWrap.className = 'gallery-frame-oval';

        const mask = document.createElement('div');
        mask.className = 'gallery-oval-photo-mask';
        mask.appendChild(picture);

        const overlay = document.createElement('img');
        overlay.src = 'assets/decorations/gold-baroque-oval.png';
        overlay.alt = '';
        overlay.className = 'gallery-oval-overlay';
        overlay.setAttribute('aria-hidden', 'true');

        ovalWrap.appendChild(mask);
        ovalWrap.appendChild(overlay);
        btn.appendChild(ovalWrap);
      } else {
        const rectWrap = document.createElement('div');
        rectWrap.className = 'gallery-frame-rect';

        ['c-tl', 'c-tr', 'c-bl', 'c-br'].forEach(pos => {
          const corner = document.createElement('span');
          corner.className = `rect-corner-ornament ${pos}`;
          corner.setAttribute('aria-hidden', 'true');
          rectWrap.appendChild(corner);
        });

        const inner = document.createElement('div');
        inner.className = 'gallery-rect-inner';
        inner.appendChild(picture);
        rectWrap.appendChild(inner);
        btn.appendChild(rectWrap);
      }

      btn.addEventListener('click', () => {
        if (typeof openLightboxImage === 'function') {
          openLightboxImage(photo.fallback || photo.src, photo.alt || `Jennina Portrait ${idx + 1}`, btn);
        }
      });

      if (photo.column === 'right') {
        rightFrag.appendChild(btn);
      } else {
        leftFrag.appendChild(btn);
      }
    });

    colLeft.appendChild(leftFrag);
    colRight.appendChild(rightFrag);
  }

  /**
   * Official Invitation & Gallery Lightbox Modal
   * Allows guests (especially on mobile) to tap to view enlarged invitation or portraits
   */
  function initInvitationLightbox() {
    const container = document.querySelector('.official-invitation-container');
    const modal = document.getElementById('invitationLightbox');
    const closeBtn = document.getElementById('lightboxCloseBtn');
    const backdrop = document.getElementById('lightboxBackdrop');
    const lightboxImg = modal ? modal.querySelector('.lightbox-enlarged-img') : null;

    if (!container || !modal) return;

    const defaultSrc = lightboxImg ? lightboxImg.getAttribute('src') : 'assets/images/jennina-official-invitation.png';
    const defaultAlt = lightboxImg ? lightboxImg.getAttribute('alt') : 'Enlarged Official Debut Invitation';
    let lastTriggerEl = container;

    function openModal(src, alt, triggerEl) {
      if (lightboxImg) {
        lightboxImg.src = src || defaultSrc;
        lightboxImg.alt = alt || defaultAlt;
      }
      lastTriggerEl = triggerEl || container;
      modal.removeAttribute('hidden');
      requestAnimationFrame(() => modal.classList.add('active'));
      document.body.style.overflow = 'hidden';
      if (closeBtn) closeBtn.focus();
    }

    openLightboxImage = openModal;

    function closeModal() {
      modal.classList.remove('active');
      setTimeout(() => {
        modal.setAttribute('hidden', '');
        document.body.style.overflow = '';
        if (lastTriggerEl && typeof lastTriggerEl.focus === 'function') {
          lastTriggerEl.focus();
        }
      }, 300);
    }

    container.addEventListener('click', () => openModal(defaultSrc, defaultAlt, container));
    container.addEventListener('keydown', (e) => {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        openModal(defaultSrc, defaultAlt, container);
      }
    });

    if (closeBtn) closeBtn.addEventListener('click', closeModal);
    if (backdrop) backdrop.addEventListener('click', closeModal);
    window.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && modal.classList.contains('active')) {
        closeModal();
      }
    });
  }

  // Initialize Dynamic Elements
  applyEventConfig();
  populateTraditionLists();
  initMobileTraditionTabs();
  populateAttireSection();
  populateRoyalGallery();
  initSectionObserver();
  initRsvpIntegration();
  initInvitationLightbox();
  initBackgroundMusic();


})();
