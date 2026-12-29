---
name: webdesign
description: Build web pages that look like a careful designer made them. Read before writing layout, type, colour, motion or component code for a site, a landing page or a product screen.
---

# Web design

A page is judged in the first second. Most pages fail for one of three reasons: nobody looked at a real reference first, the code was pasted instead of built, or nobody looked at the result.

This folder is the fix for all three. Read this file, then the files in `references/`. The rules live in `taste.md`. The order of work lives in `process.md`.

## Rules

**1. Look before you build.**
Three references minimum, from `references/where-to-look.md` or your own finds. For each one, fill the worksheet in `process.md`: the grid, the spacing unit and the two gaps, the real type sizes at phone and desktop, the palette with its roles, the radius, the shadow or glow values, and every motion with its trigger, duration, easing and stagger. Numbers. If you cannot fill the worksheet, you have not looked. Looking at ten sites and copying nothing specific is scrolling, not research.

**2. Two lanes: study, or reuse. Never a mix.**

*Study lane.* A professional site is material to learn from. Open it, deconstruct it with the worksheet in `process.md` (grid, spacing unit, real type sizes, palette, radius, shadow values, and every motion with its duration and easing), then rebuild the technique against this project's own content. Not one line of its code is taken and not one of its assets is downloaded.

*Reuse lane.* A component, model, texture, icon or font that carries an explicit licence permitting reuse is fair game. Take it, keep the credit the licence asks for, and record the licence and the source in `LICENSES.md` in the project. `free-assets.md` has the sources that state a licence and the check that takes ten seconds.

The test that separates them: if you cannot point at a licence line for the thing you took, it was the study lane, and the code has to be yours.

**3. Screenshot it, then look at it.**
No image, no done. Render at four widths, 360, 768, 1024 and 1440, save the four images, and put them next to the reference. Not from memory, not from the code, not from what the layout was supposed to do. A layout you have not seen is a layout you do not know.

A section that only works at one width is not finished. The wide screen has to hold its measure and the narrow one has to hold its touch targets, and both are design decisions rather than a scale factor.

It sizes itself without being asked. Never ask the person about breakpoints, devices, or whether they want a mobile version. Responsive is the job: build all four, check all four, and do not raise the question.

**4. One effect, done properly.**
One motion idea with correct easing, timing and restraint beats five that half work. If the page has a tilt card, a magnetic button, a scramble text, a parallax, a pointer blob and a marquee, delete four. Pick the one that carries the page's idea and spend the time on it.

**5. No invented content.**
No fake statistics, no invented client logos, no lorem ipsum, no placeholder names or avatars in anything delivered. If a number is unknown, leave it out or ask for it. An empty space is honest. A fake number is a lie in a nice font, and the person who publishes it is the one who looks careless.

**6. It has to run on a weak phone.**
Smooth scroll and smooth motion on a mid-range Android over a slow connection. Get there by fixing what is heavy (images, filters, shaders, fonts, layout thrash), not by deleting sections. Removing the part that made the page worth looking at is not a performance fix.

## Order of work

Brief first: `brief.md` has what to ask for, how to decide the rest from the logo and the subject, and the short note that goes to the person before any code. Then references deconstructed into numbers, then a written plan, then one section built and screenshotted, then the rest, then a pass at all four widths, then a performance pass. Before the last screenshot, run the page against `anti-patterns.md` and fix what it names. `process.md` has the steps and the point where you stop and ask instead of guessing. If the page has depth in it, pick the route in `3d.md` before you write the plan.

## Files

- `references/taste.md` the rules: space, type, colour, edges, depth, motion, weight, content.
- `references/brief.md` the front door: what to ask for, and the tables that turn a logo, a name and a subject into a palette, a mode, a type pairing, a layout and a motion.
- `references/process.md` the working loop, step by step, with the deconstruction worksheet.
- `references/where-to-look.md` where to study first, by what each place is good for.
- `references/3d.md` which route to use for depth, the craft of lighting and materials, performance on a phone, and the fallbacks.
- `references/free-assets.md` where to get models, textures, icons, illustrations and fonts that are free to ship, with the licence that applies and the traps.
- `references/fonts.md` a shortlist of families that are free to ship, by script and by job, with the rules for choosing and pairing.
- `references/arabic.md` right-to-left layout, Arabic type, font licensing.
- `references/bilingual.md` one site in two languages, built that way from the start.
- `references/components.md` whether a component belongs on this page, and how to adapt it until it does.
- `references/blender.md` a custom 3D asset from model to export, with the budgets that keep a phone happy.
- `references/anti-patterns.md` the shapes that make a page read as machine-made, and what to do instead.
- `examples/hero.html` a complete hero with real depth. Open it before reading `examples/hero.md`, which explains the nine decisions behind it.
- `examples/arabic.html` a page in Arabic, right to left, with the direction, type, number and font rules applied, and a self hosted Arabic face.
- `examples/settings.html` a settings interface. Same rules, different kind of page, and the place to see the component rules at work.

## Stop

Stop and ask when the open question is taste rather than fact. Two directions that both fit the brief, a missing photo, a brand colour that fails contrast, a reference you cannot open. Ask with two concrete options, not with an open question. `process.md` has the wording.
