# Where to look

Every link here was opened and read while writing this file. Sites move, so if one is dead, find the replacement rather than citing it.

How to use the page: take one reference for composition, one for the kind of block you are actually building, one for motion if the page has motion, and one for depth if the page has depth. Deconstruct each one into numbers with the worksheet in `process.md`.

This page is for studying. For files you can actually ship (models, textures, HDRIs, icons, illustrations, fonts), use `free-assets.md`, which states the licence for each source. For a shortlist of families to actually set text in, use `fonts.md`. A gallery gives you a whole site, which is usually too much to copy and too little to learn from. Take the technique, not the mood.

## Whole pages, for composition

- **https://godly.website/** a curated gallery of sites, one poster per entry with the designer credited. Take: how a first screen is composed, and how a long page is paced between dense and quiet sections.
- **https://land-book.com/** a landing page gallery with a category split into Websites, Sections and Mobile. Take: the Sections category, one block at a time, which is the closest thing to the piece you are building.
- **https://www.awwwards.com/** award entries and current nominees, heavy on motion and WebGL. Take: motion ideas and how far a page can be pushed. Treat it as a ceiling, not a floor: most entries are far heavier than a product page should be.
- **https://onepagelove.com/** hand-picked since 2008, tagged by type (landing page, service, startup) and also indexing sections, typefaces and templates. Take: a single section that solves the same problem you have, and the tag that tells you what kind of page it is.

## Product screens and flows

- **https://refero.design/** real product screens grouped into flows: signing up and onboarding, logging in, subscribing, adding to cart, chatting. Take: how a real product lays out a step, a settings row, an empty state. This is where to look when the page is an interface rather than a landing page.

## Components and effects

Read the licence before you reuse anything. A component library that is open source still has a licence file, and a community gallery does not license its items for you just because the site says it is free.

- **https://21st.dev/** a large library of React and Tailwind components, templates and theme presets, with live previews. Take: the composition of a hero or a pricing block, and the way a shader or gradient is layered. Build it yourself against your content.
- **https://ui.aceternity.com/** over 200 React and Tailwind components aimed at landing pages, effect heavy: carousels, sliders, hero blocks. Take: an effect idea and the shape of its timing.
- **https://uiverse.io/** thousands of community buttons, inputs, loaders and cards, copyable as HTML, CSS, Tailwind, React or Figma. Take: a treatment for a small element you are stuck on. Check the licence on the individual item, not the site's headline claim.
- **https://ui.shadcn.com/** composable, accessible components with sensible defaults and code you own. Take: the behaviour of a control, meaning focus, disabled, error and keyboard handling, rather than its look. This is the reference for how a form should feel, not how it should be styled.

## Motion

- **https://easings.net/** a cheat sheet of easing curves with their CSS values. Take: choose the curve by its shape, then copy the value. Arrivals ease out, exits ease in.
- **https://motion.dev/docs** animation for React, JavaScript and Vue, with springs and gestures. Take: spring settings for anything that should feel physical.
- **https://gsap.com/** a timeline based animation library, free for everyone now. Take: timelines for sequences, where one thing waits for another.
- **https://gsap.com/docs/v3/Plugins/ScrollTrigger/** the scroll plugin: trigger, scrub, pin, snap. Take: how to tie a sequence to scroll position and how to pin a section while a story plays.
- **https://scroll-driven-animations.style/** demos and tools for scroll driven animations built on CSS rather than a library. Take: parallax and reading indicators done with no script at all, which is the cheapest way to get them.
- **https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_scroll-driven_animations** the reference for the CSS scroll timeline itself. Take: the property list and the browser support note before you promise the effect.
- **https://tympanus.net/codrops/** long running tutorials and demos, each one a technique explained rather than a component to paste. Take: the technique, then write it against your own markup.

## Type

- **https://fonts.google.com/knowledge** original guides to typography from the Google Fonts team, from choosing a face to setting a scale. Take: the vocabulary, so you can name what is wrong with a heading instead of just feeling it.
- **https://fontpair.co/** browsing and remixing font pairings. Take: a display and text pairing that was drawn to sit together, rather than two fonts that look fine alone.
- **https://utopia.fyi/** fluid type and space scales: define a small screen scale and a large screen scale, then let the browser interpolate between them. Take: the generated custom properties for type and space, which removes most of the breakpoint fiddling.
- **https://fonts.google.com/?subset=arabic** the Arabic subset of the catalogue, which listed 47 families at the time of writing. Take: a family, then read the licence on its own page before shipping it.

## Colour

- **https://realtimecolors.com/** puts a palette and a type pairing onto a real page layout instead of onto swatches. Take: a check that the palette survives contact with real text and real buttons.
- **https://webaim.org/resources/contrastchecker/** contrast pass or fail for a pair of hex values, at normal and large text sizes, against WCAG AA and AAA. Take: the actual ratio for your muted text, which is the one that usually fails.

## 3D

- **https://threejs.org/examples/** the example index for three.js: hundreds of scenes, each with source. Take: the closest existing scene to what you want, then adapt it. Do not start a scene from an empty canvas.
- **https://spline.design/** a browser based 3D editor with animation and export for the web. Take: a scene you can compose and export instead of modelling by hand, when the 3D is decoration rather than the product.

For models, textures and environment maps that are free to ship, see `free-assets.md`. For the route decision and the numbers, see `3d.md`.

## Arabic and right to left

- **https://rtlstyling.com/** "RTL Styling 101", a long guide to styling for right to left in CSS. Take: the patterns for mirrors, logical properties and mixed direction text.
- **https://www.w3.org/International/questions/qa-html-dir** the structural side: setting direction at the document and block level, and how it interacts with tables and forms. Take: the correct `dir` and `lang` setup, and the cases where a block needs its own direction.
- **https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_logical_properties_and_values** the logical property reference: start and end instead of left and right. Take: the property names, so the layout flips without a second stylesheet.

## Speed

- **https://web.dev/articles/vitals/** the core metrics and what counts as good: largest contentful paint, interaction to next paint, cumulative layout shift. Take: the thresholds, so "fast enough" is a number rather than a feeling.
