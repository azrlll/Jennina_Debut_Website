/**
 * ============================================================================
 * JENNINA'S 18TH BIRTHDAY DEBUT — CENTRALIZED EVENT CONFIGURATION
 * ============================================================================
 * Edit this single file to update the event date, time, venue, RSVP links,
 * background music, 18 Traditions honorees, or attire palettes across the
 * entire website automatically.
 */

window.DEBUT_CONFIG = {
  celebrant: {
    name: 'Jennina',
    age: 18,
    monogram: 'JENNINA • A DECADE AND EIGHT'
  },

  event: {
    isoDateTime: '2027-02-05T16:30:00+08:00',
    dateDisplay: 'FEBRUARY 5, 2027',
    dateFormatted: 'February 5, 2027',
    month: 'February',
    day: 5,
    year: 2027,
    weekday: 'FRIDAY',
    weekdayTitle: 'Friday',
    timeDisplay: '4:30 PM',
    timezoneLabel: 'Philippine Time'
  },

  venue: {
    name: 'Stalla Suites Events Places',
    hall: 'Pandora Hall',
    addressLine1: '1008 Quezon Avenue, Paligsahan,',
    addressLine2: 'Diliman, Quezon City, 1003 Metro Manila',
    landmark: 'Beside Classique Bar & Spa, in front of Fisher Mall.',
    mapsUrl: 'https://www.google.com/maps/search/?api=1&query=Stalla+Suites+Events+Place+1008+Quezon+Avenue+Paligsahan+Diliman+Quezon+City'
  },

  rsvp: {
    deadline: 'January 15, 2027',
    url: 'https://3gtkwbxbwf.zite.so',
    messengerUrl: '',
    policyNotice: 'NO RSVP, NO SEAT'
  },

  music: {
    title: 'Waltz No. 2 by Dmitri Shostakovich',
    src: 'assets/audio/waltz-no-2.mp3',
    volume: 1.0,
    loop: true
  },

  traditions: {
    roses: {
      id: 'roses',
      containerId: 'listRoses',
      title: '18 Roses',
      tagline: 'The First Dance & Guiding Gentlemen',
      names: [
        'Jielun Martija',
        'Ralph Chandler',
        'Kurt Uy',
        'Kody Uy',
        'Kevin Real',
        'Karl Real',
        'Giovanni Mendoza',
        'Kimpee Sta. Rufina',
        'Angelo Torqueza',
        'Jemil Alegre',
        'Alexander Hadloc',
        'Ahmir Caballero',
        'Prince Cruz',
        'Rasheed Sobrepeña',
        'Emmanuel Espiritu',
        'Michael Uy',
        'Roland Berango',
        'Hanz Chandler'
      ]
    },
    candles: {
      id: 'candles',
      containerId: 'listCandles',
      title: '18 Candles & Treasures',
      tagline: 'The Guiding Lights & Warm Wishes',
      names: [
        'Lesly Piñonal',
        'Katrine De Luna',
        'Jerlen Buenzalida',
        'Jeremy Isipin',
        'Lerizel Martos',
        'Mae Castillejos',
        'Kashmire Clemente',
        'Amber Castillano',
        'Amber Timbang',
        'Earl Ricofuerto',
        'Aeyesha Ygrubay',
        'Franzchesca Ramiscal',
        'Jessica De Jesus',
        'Regine Magallanes',
        'Glendalyn Caoile',
        'Ma. Shaina Uy',
        'Queenie May Uy',
        'Maria Lucila Avinado'
      ]
    },
    blueBills: {
      id: 'blueBills',
      containerId: 'listBlueBills',
      title: '18 Blue Bills',
      tagline: 'Prosperity & Future Horizons',
      names: [
        'Maria Luz Avinado',
        'Khaye Prodigo',
        'Regen Sansolis',
        'Zara Sangalan',
        'Janine Retoma',
        'Wilynne Sual',
        'Raymund Nava',
        'Heidi Aganinta',
        'Ronnie Cabanting',
        'Andrea Gonzales',
        'Richard Solas',
        'Susette Amora',
        'Armina Buendicho',
        'Gessa Dellomas',
        'Maricel Tangalin',
        'Rose Marie Uy',
        'Rosanna Real',
        'Jeffril Alegre'
      ]
    },
    shots: {
      id: 'shots',
      containerId: 'listShots',
      title: '18 Shots',
      tagline: 'Celebratory Cheers & Lasting Bonds',
      names: [
        'Katrine De Luna',
        'Alexander Hadloc',
        'Jerlen Buenzalida',
        'Franzchesca Ramiscal',
        'Kashmire Clemente',
        'Rasheed Sobrepeña',
        'Jeremy Isipin',
        'Mae Castillejos',
        'Amber Timbang',
        'Raniel Villamor',
        'Angelo Torqueza',
        'Kimpee Sta. Rufina',
        'Maria Luz Avinado',
        'Rico Romero',
        'Wilynn Sual',
        'Kody Uy',
        'Karl Real',
        'Queenie May Uy'
      ]
    }
  },

  attire: {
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
      colors: [
        { name: 'Ivory', hex: '#FFF5DC', isLight: true, enabled: true, matches: [1, 4] },
        { name: 'Khaki', hex: '#C6B69C', isLight: true, enabled: true, matches: [0] },
        { name: 'Plum', hex: '#58233E', isLight: false, enabled: true, matches: [5] },
        { name: 'Brown', hex: '#361F11', isLight: false, enabled: true, matches: [4] },
        { name: 'Rust', hex: '#BE4B0C', isLight: false, enabled: true, matches: [3] },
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
  },

  gallery: {
    kicker: 'A Glimpse of the Celebrant',
    title: 'Royal Gallery',
    subtitle: "Celebrating Jennina's Eighteenth Year in Timeless Elegance",
    photos: [
      {
        src: 'assets/gallery/jenn-portrait-1.webp',
        fallback: 'assets/gallery/jenn-portrait-1.jpg',
        alt: 'Jennina in an emerald green gown in an enchanted garden',
        frame: 'rect',
        column: 'left',
        objectPosition: '50% 18%'
      },
      {
        src: 'assets/gallery/jenn-portrait-2.webp',
        fallback: 'assets/gallery/jenn-portrait-2.jpg',
        alt: 'Jennina seated in an emerald tulle ballgown with floral bouquet',
        frame: 'oval',
        column: 'right',
        objectPosition: '50% 18%'
      },
      {
        src: 'assets/gallery/jenn-portrait-4.webp',
        fallback: 'assets/gallery/jenn-portrait-4.jpg',
        alt: 'Jennina seated in a regal crimson red ballgown',
        frame: 'oval',
        column: 'left',
        objectPosition: '50% 16%'
      },
      {
        src: 'assets/gallery/jenn-portrait-6.webp',
        fallback: 'assets/gallery/jenn-portrait-6.jpg',
        alt: 'Jennina in a silver-white lace gown surrounded by garden blooms',
        frame: 'rect',
        column: 'right',
        objectPosition: '50% 22%'
      },
      {
        src: 'assets/gallery/jenn-portrait-3.webp',
        fallback: 'assets/gallery/jenn-portrait-3.jpg',
        alt: 'Jennina smiling in a white lace gown beside enchanted florals',
        frame: 'rect',
        column: 'left',
        objectPosition: '50% 16%'
      },
      {
        src: 'assets/gallery/jenn-portrait-5.webp',
        fallback: 'assets/gallery/jenn-portrait-5.jpg',
        alt: 'Jennina in a crimson red gown beneath a crystal chandelier',
        frame: 'rect',
        column: 'right',
        objectPosition: '50% 16%'
      }
    ]
  }
};
