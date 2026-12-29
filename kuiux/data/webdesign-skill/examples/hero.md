# The hero, and why it looks like that

Open `hero.html` in a browser before reading this. It is one file, with its two fonts in `fonts/` and no network requests.

## The direction, in one sentence

A sprite sheet printed on paper, lying on a light table, with the tool's grid, a selected frame, a cut line and a lens on it.

That sentence is the whole design. Every element comes from it, which is why the page does not look like a dark hero with a glowing object, the shape that most generated pages arrive at.

## Why it is light

The artifact is paper. A sheet is something you print, cut and pin up, so the page is the material it lives on. That is the rule in `brief.md`: when the subject has a physical artifact, follow the material.

Light also does something useful: it is the opposite of what every tool in this category does. A dark page would have been the safe choice and the forgettable one.

## What carries the composition

The headline. "One sheet in. Every frame out." is set in Bricolage Grotesque at 82px with tracking at -0.042em, in two lines at the left edge, and it is the largest thing on the page by a wide margin. The sheet sits to its right with air between them, so the eye reads the sentence first and the object second, which is the order the product needs.

Everything else is small on purpose: a 14px kicker, an 18px lede, three 14px facts. One loud element, and the rest quiet.

## The nine decisions

1. **A paper surface with a grid.** A cool paper (#e7eae4) with a 28px grid at 4.5% ink and 35% grain, so the flat colour has a surface and the page reads as a cutting mat rather than a colour swatch.
2. **Two families, no mono.** Bricolage Grotesque for the headline and the wordmark, Inter for everything else. A monospace face for the small labels would have been the tell, so the numbers use Inter with tabular figures.
3. **The sheet is an object, not an image.** It sits in a 1500px perspective at `rotateX(13deg) rotateY(-11deg) rotateZ(-3deg)`, with a 1px border, a 3px paper edge under it and a two part shadow. The crop marks are outside the sheet, because that is where crop marks live.
4. **The tool's own overlay.** A 26px ruler with real ticks along the top edge, a 1px cell grid at 7% ink over the art, and the file name under the sheet. These are the interface, drawn as print furniture.
5. **One selection, one cut.** The selected frame has a 2px vermilion border and four handles. The cut line runs down the same edge, dashed, in the same vermilion. Two marks, one story: this frame is chosen, and it is about to come off the sheet.
6. **A lens that is glass.** A 134px circle on the sheet's corner, rotating with the sheet because it lies on it. Inside: the selected frame at 5x. On top: a white rim, a soft inner shade at the bottom, one specular highlight at the top left, and a shadow on the paper. No blur, because blur alone is not glass.
7. **One motion.** The sheet settles: it rises 22px and straightens from 4.5 to 3 degrees over 900ms on `cubic-bezier(0.16, 1, 0.3, 1)`. The lens fades and scales from 0.86 to 1 over 700ms, starting 260ms in. The cut line draws from the top over 700ms. One moment, not four effects.
8. **The sprite is real.** Eight frames of a coin turning, drawn from `Math.cos` on the frame index, in two tones of ink, on a canvas at 6x. The "32 px" and "8 frames" labels come from the same constants the canvas uses, so the numbers cannot drift from the art.
9. **Four widths, each designed.** At 1440 it is two columns. At 1024 the sheet shrinks and the scene loses its negative margin, because that is where the columns stop earning their width. At 768 it is one column with the sheet under the text. At 360 the rotation shallows, the crop marks pull in, the lens drops to 84px, and the navigation keeps only the action.

## The tells it avoids

The page is built against `anti-patterns.md`, and against the newer marks that came out of the research:

- No single word in the headline in a different colour or italic.
- No tracked all-caps label over the heading.
- No row of small facts joined with middle dots.
- No monospace for the small labels.
- No near-black page with one acid accent.
- No arrow after the links.
- No row of three identical cards.
- No glass card floating in a dark field with a glow behind it.

Each of those is one line of CSS, and each would have made the page look like every other page.

## What to change for another product

- The headline: the same two-line shape works for any product with an input and an output. Keep the rhythm, change the words.
- The sheet: swap `drawFrame` for whatever the product makes. The grid, the ruler, the selection and the lens stay.
- The accent: one value, `--accent`, used on the selection, the cut line and the button. Change it in one place.
- The paper: a cooler or warmer surface changes the mood more than any other single value.

## Checks this page passes

- No horizontal scroll at 360, 768, 1024 or 1440.
- Buttons 52px tall, focus rings on every control, real text at every width.
- Reduced motion: the sheet, the lens and the cut line are static, and the page still reads.
- No network requests. Two local fonts, one HTML file.
