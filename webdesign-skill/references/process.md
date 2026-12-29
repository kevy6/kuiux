# Process

## 1. Brief

One paragraph, written down before anything opens: who the page is for, the single action it should produce, and what the visitor already knows when they land.

If the action cannot be said in one sentence, the page has no job, and no amount of design can be judged as good or bad. Fix the sentence first.

## 2. Look, and deconstruct

Open three to five references from `where-to-look.md`, or better, from your own search in the same product category. Then fill this worksheet for each one in `design-notes.md`. Numbers and values, not adjectives.

```
Reference: <url>
What it is: <a checkout, a portfolio hero, a pricing block>
Grid: <12 columns centred at 1200, or 4 columns, or full bleed>
Spacing unit: <4 or 8>   Inside gap: <24>   Between gap: <80>
Type:  display <family, 74px desktop, 40px phone, line height 0.98, tracking -0.035em>
       text    <family, 18px desktop, 17px phone, line height 1.6, measure 44ch>
Palette: bg <#08090b> surface <#12151a> text <#f3f5f4> muted <#9aa3a8> accent <#8ef0b4> line <9% white>
Radius: <18px card, 999px button, 13px chip>   Border: <1px at 9% white>
Shadow / glow: <inset 0 1px 0 at 22% white, 0 34px 70px -30px black, 0 0 80px -20px accent at 40%>
Motion: <what moves> | trigger <load, scroll into view, pointer> | duration <520ms> | easing <cubic-bezier(0.22, 1, 0.36, 1)> | stagger <80ms>
Depth: <CSS 3D, WebGL, or none> | <perspective 1300, rotateX 54, layer gap 26>
```

Rules for this step:

- Every line gets a value. "Clean and modern" is not a finding, and neither is "nice use of whitespace".
- If you cannot fill a line, you have not looked at that part of the page. Go back to it.
- Measure in the browser, not by eye: the inspector gives you the real sizes, the real gaps and the real curve.
- At least one reference for layout, one for the kind of block you are building, one for motion if the page has motion, and one for depth if the page has depth.
- At least one should be a product in the same category. A portfolio is not a reference for a checkout.
- Screenshot each reference and keep it. A live page changes; your comparison should not.

## 3. Plan before code

Same file, below the references:

- Sections in order, one line each, with the job of each in a few words.
- Motion list: what moves, when it starts, how long, which easing.
- Palette: hex values with the role (background, surface, raised surface, text, muted text, accent, border).
- Type: two families, and the scale at phone and at desktop.
- Spacing unit, the inside gap, the between gap.
- The one effect the page is built around.
- If the page has depth: the route from `3d.md`, and the numbers that go with it (perspective, angles, layer count, light direction, object budget).

No code until this exists. The plan reuses the numbers you measured, adjusted to this project's content: the same structure where it fits, a different size only when the content demands it, and the difference written down. The plan is what you hold the build against when you stop being able to see the page clearly.

## 4. Stop and ask

Stop when the open question is taste rather than fact:

- Two directions both fit the brief and only the person paying for it can pick.
- The content is missing and the layout depends on it: a photo, a logo, a real number, the actual product name.
- The brand colour fails contrast and the fix changes the brand.
- The brief names a reference you cannot open: a screenshot, a private link, "like that site".
- The page has to make a claim, and the true claim is not in front of you.

Ask with a choice, not a question mark. "Two directions. A is a dark full-width scene with the text over it, B is a light split with the product on the right. A carries the mood you described; B is easier to read on a phone. I would build A and check it on the phone first."

A concrete pair is answered in ten seconds. "What do you want it to feel like" is answered next week.

## 5. Build one section first

Start with the section that sets the system: usually the hero, or the first content block if the hero is simple.

Build it at two widths from the start: 360 and 1440. Not phone first and not desktop first, because those are two compositions and one does not scale into the other, and 768 and 1024 are two more that will be checked before the page is done. At 360 the hierarchy has to be real, because there is no room to hide a weak idea beside a wide column. At 1440 the measure has to hold, or the paragraph becomes a wall.

The first section fixes the type scale, the spacing unit, the radius, the shadow, the accent and the border. Every later section reuses those. A new colour or a new size halfway down the page is a decision, so add it to the plan before you use it.

## 6. Screenshot and compare

Render at 360, 768, 1024 and 1440. Save the images. Put the reference beside them and read the pair, not the page.

What to look for, in this order:

1. The gap between groups. Is it clearly bigger than the gap inside them.
2. Heading to its text, compared with heading to the block above.
3. Line length at 1440. Anything over about 80 characters is a wall.
4. Contrast on the muted text, which is the text most often too light.
5. The accent: is it doing one job.
6. The cards, if there are cards: do they carry the same weight.
7. The first screen at 360 and at 1440: what is visible before scrolling, and whether the main action is in it.

Fix, then shoot again. Two rounds is the minimum. The first screenshot always shows something, and that something is usually the thing you would have shipped.

## 7. Build the rest

Same system, reused. If a section needs a new component, build it from the same tokens: same radius, same border, same gap, same shadow recipe. Consistency is not a style, it is what stops a page looking assembled from parts.

## 8. Width pass

Four widths, every time: 360, 768, 1024 and 1440. Each one has its own decisions, and none of them is another one scaled. Never ask whether a mobile version is wanted; it is part of the page.

**360, the phone.**

- No horizontal scroll. Check `document.documentElement.scrollWidth` against `clientWidth`, do not eyeball it.
- Tap targets 44 by 44 minimum, and not touching each other.
- No state that only appears on hover. Anything hidden until hover does not exist here.
- The sticky header does not cover the first heading after an anchor jump.
- Text over an image has a scrim or a solid panel behind it, always, not only where it happens to look fine on your screen.
- Long words, URLs and email addresses wrap instead of overflowing.
- The page works with the keyboard open: no field hides behind it.

**768, the middle.**

- Two columns is the trap here. Check that the type scale is not the desktop one squeezed into a narrower box, and that a three card row has not become three slivers.
- The measure holds without the sidebar, and the sidebar does not become a second page.
- The navigation still works: a full menu that no longer fits is a broken menu.

**1024, the tablet on its side.**

- This is where a two column layout usually breaks. Check whether the columns still earn their width, or whether the page should be one column with a wider measure.
- A sidebar at 1024 is usually a mistake. A three card row is usually a squeeze.
- The navigation is the other casualty: a full menu at 1024 either fits or it needs a different form, and a menu that half fits is worse than either.

**1440, the desktop.**

- The measure stays between 45 and 75 characters. A paragraph running the full width of a 1440 screen is the most common fault on a large display.
- Hover, pointer and active states exist, and each changes one thing.
- Keyboard focus is visible on every control, and the tab order follows the visual order.
- The content does not stretch to the window edge: a max width with a centred column, or a grid with a real second column.
- Empty space is placed, not left over. At 1440 a section with everything pushed into one corner reads as unfinished.

**All four.** A section that only works at one width is not finished. If the hero is a split at 1440 and a stack at 360, that is two compositions, and both were designed. One shrunk into the other is how a page looks broken on a phone.

## 9. Performance pass

- Throttle the CPU 4x, on a slow network, and scroll the whole page.
- Check that the largest element on screen is not a full-bleed image and not a heading waiting on a font.
- No layout shift when images and fonts land. Give media a size, give the font a metric-matched fallback.
- Count WebGL canvases and cap the pixel ratio at 2. A 3x canvas on a phone renders three times the pixels for a difference nobody sees.
- If something is heavy, compress it, subset it, lower its resolution, or move it below the fold. Do not delete it and do not tell yourself it was optional.

## 10. Final pass

- Every number, name and logo on the page is real, or it is not on the page.
- Focus ring visible on every control, tab order follows the visual order.
- Alt text on the images that carry meaning, empty alt on the ones that do not.
- Hover, active and disabled states on everything clickable.
- Empty, loading and error states for anything that fetches.
- One last look at all four screenshots with fresh eyes, next to the reference.

## 11. Hand off

Report four things: what was built, the references and what was taken from each, what is still open, and what was not done.

If something was cut for time, say so. A page that looks finished and is missing a section is worse than a page that says what it is missing.
