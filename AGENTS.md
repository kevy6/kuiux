# Design rules

Before writing layout, type, colour, motion or component code in this project, read `webdesign-skill/SKILL.md`. The short version:

1. **Look before you build.** Three references minimum, deconstructed into numbers before any code.
2. **Two lanes: study, or reuse. Never a mix.** Study lane: deconstruct and rebuild the technique, take no code and no asset. Reuse lane: only with an explicit licence, credit kept, licence recorded.
3. **Screenshot it, then look at it.** Render at 360, 768, 1024 and 1440, and look at all four before saying done.
4. **One effect, done properly.** One motion idea with correct easing and timing. Delete the other four.
5. **No invented content.** No invented numbers, logos, testimonials, names or placeholders.
6. **It has to run on a weak phone.** Smooth on a mid-range phone without deleting what made the page worth looking at.

## The two lanes

The test that separates them: if you cannot point at a licence line for the thing you took, it was the study lane, and the code has to be yours.

## Widths

- **Four widths, four compositions.** 360, 768, 1024, 1440. A single column at 1440 is a page that never used the screen; four columns at 360 is a page that never met a thumb. 1024 is a tablet held sideways and it is where a two column layout usually breaks, so it gets its own pass rather than being assumed from its neighbours.
- **A section that only works at one width is not finished.** The wide version has to hold its measure and the narrow one has to hold its touch targets, and both are decisions.
- **Touch has no hover.** Anything that appears on hover does not exist on a phone. The same content needs a visible state or a tap.

## Before you call it done

- Four screenshots, 360, 768, 1024 and 1440, looked at with your own eyes. No image, no done.
- The page checked against `webdesign-skill/references/anti-patterns.md`.
- No invented numbers, names, logos or testimonials anywhere on the page.
- The page still usable with the motion stopped and the scene missing.

Full detail, in `webdesign-skill/references/`: taste, process, where-to-look, fonts, 3d, blender, free-assets, components, bilingual, arabic, anti-patterns.

Built from the folder by build.py. Edit the folder, then run build.py again.
