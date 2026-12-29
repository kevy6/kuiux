# Rules

Each rule is something you can check against your own work. If a rule and a reference disagree, the reference wins only when you can say why in one sentence.

## Space

- **Pick one unit and stay on it.** 4 or 8. Every margin, padding and gap is a multiple of it. A 13px gap means no unit was picked, and the page will feel slightly wrong everywhere without anyone being able to say where.
- **Two gaps, not six.** One for the space inside a group, one for the space between groups. The second is at least double the first. A page with gaps of 16, 18, 20, 24 and 28 has no rhythm, only noise.
- **A heading sits closer to its own text than to what came before.** 24px below a heading and 32px above it makes the section read as one grey block. Reverse those numbers and the same content organises itself.
- **Padding inside a card is equal on all sides** unless there is a reason you can name. 24 top and 40 bottom is not a style, it is a slip.
- **Fix the spacing before adding decoration.** If a block feels wrong, the border, the gradient and the icon will not save it. The gap is usually the problem.

## Type

- **Two families.** One for display, one for text. A third only for code.
- **Body 17 to 18px on a phone.** 16 is the floor. Below that is a decision to be unreadable.
- **Line height 1.5 to 1.65 for body, 1.02 to 1.12 for a heading over 48px.** Long lines with tight leading are the two most common faults on a landing page, and both are one number away from being fine.
- **Measure 45 to 75 characters.** Set `max-width: 60ch` on paragraphs instead of a pixel width, so the line length survives a font change.
- **Weight and space before size.** Three text sizes carry most pages. Eight sizes mean none of them signals anything.
- **Numbers in a column get `font-variant-numeric: tabular-nums`** and align on the decimal. Ragged digits read as sloppy in a price table and nobody knows why.
- **No letter-spacing on Arabic.** It severs the joins and the word stops being a word. A Latin label in small caps can take 0.06em. Arabic takes none.
- **One alignment per block.** A centred paragraph longer than two lines is hard to read. Centre the heading, start the paragraph.

## Colour and light

- **One accent.** It marks the action you want taken. Three accents means the eye has nothing to follow.
- **Contrast 4.5:1 for body text, 3:1 for large text and for the border of a control.** Check the two hex values in a contrast checker. The eye lies, especially on dark backgrounds.
- **A light version is the dark design recoloured, not redrawn.** Same layout, same weights, same shadow direction, same illustration, different palette. If the light version needed new drawings, it is a second design, and the mismatch shows the moment someone toggles it.
- **Off-black on off-white reads calmer than pure black on pure white.** #111 on #f7f7f7 at small sizes. #000 on #fff is loud before anyone reads a word.
- **Two shadows read as light, one reads as a sticker.** A tight shadow for contact, a wide soft one for depth. One hard grey blur does neither.
- **Never colour text to carry meaning alone.** A red label with no word is invisible to a good number of readers. Pair the colour with a word or an icon.

## Cards, edges, glow, glass

- **A set of cards carries the same visual weight.** One card with a big 3D scene next to two flat ones looks broken, even when each card is fine alone. Balance mass, not pixel count: the busy card gets more padding and a quieter background, not a bigger picture.
- **Shadow inside the card as well as under it.** A 1px inset highlight along the top edge plus a soft outer shadow. A card with only an outer shadow looks pasted onto the page rather than sitting on it.
- **Edge glow is medium.** You should be able to see it and not be able to point at where it ends. A visible start and stop means too strong; nothing visible on a dark card means too weak. A 1px bright top edge plus roughly 40px of soft spread is usually the whole recipe.
- **Blur alone is not glass.** Real glass bends what is behind it: a bright inner top border, a rim at the corners, a soft shadow underneath, and something with contrast behind it to bend. If refraction is not possible, ship a solid frosted panel and stop calling it glass. The word is what makes it look fake.
- **One radius scale** for cards, buttons, inputs and pills, in descending size. Two radii on the same element is an accident.
- **One border treatment everywhere.** 1px, 8% white on dark, 8% black on light. A border that changes weight between sections reads as a rendering bug.
- **A hover state changes one thing.** Colour, or lift, or glow. All three at once looks nervous.

## Depth

- **Depth is hierarchy, not decoration.** One object in focus, one light direction, one shadow. A hero with one well lit object reads as expensive; six props read as a student scene.
- **An object with no shadow under it looks pasted on.** A blurred ellipse behind it is the cheap version and it is enough for most pages.
- **Layers read as depth only when they differ in more than one way.** Size, brightness and offset together. A stack of identical planes shifted a few pixels is a shadow, not a third dimension.
- **A tilted plane needs thickness.** Two or three planes behind the top one, darker and slightly smaller, give the edge that turns a screenshot into an object.
- **Nothing in 3D may block the page.** No scene delays the heading, the button or the scroll. The page is usable before the object arrives.
- **If the scene cannot run, the still image is the design.** Check the still. If it is a grey box, the fallback is not done.
- **CSS 3D beats a WebGL scene when the depth is decoration.** Reach for a real scene when the object is the product, and for transforms when the depth is the mood. `3d.md` has the decision and the numbers.

## Motion

- **Everything that enters eases.** Linear entry reads as broken, because nothing in the world arrives at a constant speed. Ease-out to arrive, ease-in to leave. `cubic-bezier(0.22, 1, 0.36, 1)` is a safe default for arrivals.
- **Duration by distance.** 150 to 250ms for a button, a tooltip, a tab. 400 to 700ms for a section reveal. Over a second only for an ambient loop that never resolves.
- **Stagger 60 to 120ms.** A 500ms stagger makes a page feel slow even when every item is fast.
- **Motion follows the scroll or ignores it.** An element drifting up while the page moves down is a fight, and it loses: it reads as lag.
- **A marquee runs on its own clock at a steady speed.** Tied to scroll speed it jumps the moment someone flicks and stops dead when they stop.
- **Orderly, not random.** A group moving together follows one path at a steady rhythm, evenly spaced. Random directions and random delays read as a bug, not as energy.
- **Transform and opacity only.** Animating width, height, top, box-shadow or filter on a large element drops frames on a phone, every time.
- **Respect reduced motion.** Under `prefers-reduced-motion: reduce`, turn off parallax, autoplay, loops and long transitions, and keep short opacity fades.
- **Nothing moves without a reason.** Decoration that loops forever competes with the content and wins, which is the wrong thing to win.

## Scroll

- **Pin a section only when there is a story across the pin.** A pin that holds while one caption fades is three seconds of nothing.
- **Never take over the wheel or the touch gesture.** Custom scroll physics break trackpads, phones and every assistive path at once.
- **Scroll the whole page before calling it smooth.** Jank shows up in the middle, not at the top.

## Weight and speed

- **Images: correct size, modern format, `width` and `height` set, lazy below the fold.**
- **Fonts: subset, preload the one above the fold, `font-display: swap`,** and check the fallback does not jump the layout when the real face lands.
- **One WebGL canvas.** Two contexts on one page is a stutter generator.
- **Reserve space for anything that arrives late.** Layout shift is the cheapest fault to avoid and the most obvious when you do not.
- **Test with the CPU throttled 4x on a slow connection.** If a frame drops, fix the cause. Deleting the section is not a fix.
- **The page is usable before the last image lands.** Text, layout and the main action work first; the decoration fills in.

## Content and copy

- **No invented numbers, logos, testimonials, names or avatars.** If the page needs proof and there is none, design around the gap instead of filling it with fiction.
- **Name the thing, then say what it does.** "Turn a sprite sheet into frames" beats "Empower your creative workflow".
- **Cut the words that only fill space.** "We are passionate about", "in today's world", "seamlessly". They cost the reader time and buy nothing.
- **Real text in the design from the first screenshot.** Lorem ipsum hides every problem worth finding: length, wrapping, awkward words, empty states.
- **A link says where it goes.** "Read the docs", not "click here".

## Widths

- **Four widths, four compositions.** 360, 768, 1024, 1440. A single column at 1440 is a page that never used the screen; four columns at 360 is a page that never met a thumb. 1024 is a tablet held sideways and it is where a two column layout usually breaks, so it gets its own pass rather than being assumed from its neighbours.
- **It sizes itself without being asked.** Never ask about breakpoints, devices, or a mobile version. The page responds because that is the job, not because someone chose it.
- **A section that only works at one width is not finished.** The wide version has to hold its measure and the narrow one has to hold its touch targets, and both are decisions.
- **1024 is its own design.** Two columns at 1024 either get a narrower measure or they stop being two columns. Check which one your layout does, and whether the answer was chosen.
- **Touch has no hover.** Anything that appears on hover does not exist on a phone. The same content needs a visible state or a tap.
- **Desktop has three states, and they all matter.** Hover, pointer and keyboard focus. Focus is as visible as hover, and the tab order follows the visual order.
- **Measure at 1440, not at 360.** Set the paragraph width in `ch` and check it at the widest screen the design targets. 45 to 75 characters is the range.
- **Tap targets at 360.** 44 by 44 minimum, with space between them, and nothing important within a thumb's width of the screen edge.
- **A hero is not one composition.** Split at 1440, stacked at 360, and both designed. The mobile version is not the desktop version with a smaller heading.

## The last five minutes

Run this list on the built page before you report it done.

1. At 360, 768, 1024 and 1440: no horizontal scrollbar, nothing clipped, nothing stretched past its measure.
2. Tap targets at least 44 by 44, with space between them.
3. Contrast checked on the real colours, not the intended ones.
4. A visible focus ring on every control, and tab order that follows the eye.
5. Every image that carries meaning has alt text; every decorative one has an empty alt.
6. The sticky header does not cover the first heading after an anchor jump.
7. Empty, loading and error states exist for anything that fetches.
8. Reduced motion: the page with the loop stopped, and the scene replaced by a still that is worth looking at.
9. Four screenshots, 360, 768, 1024 and 1440, looked at side by side with the reference.
