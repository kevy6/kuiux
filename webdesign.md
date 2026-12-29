# Web design

Build web pages that look like a careful designer made them. Read before writing layout, type, colour, motion or component code for a site, a landing page or a product screen.

This is the portable version. The full version is a folder of files, and the detail lives there. If the place you are working can read files, read `webdesign-skill/SKILL.md` and the files in `webdesign-skill/references/` instead of this page. If it cannot, this page is enough to build a page that does not look machine-made.

## The six rules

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

## Rules that change the most decisions

- **Pick one unit and stay on it.** 4 or 8. Every margin, padding and gap is a multiple of it. A 13px gap means no unit was picked, and the page will feel slightly wrong everywhere without anyone being able to say where.
- **Two gaps, not six.** One for the space inside a group, one for the space between groups. The second is at least double the first. A page with gaps of 16, 18, 20, 24 and 28 has no rhythm, only noise.
- **A heading sits closer to its own text than to what came before.** 24px below a heading and 32px above it makes the section read as one grey block. Reverse those numbers and the same content organises itself.
- **Two families.** One for display, one for text. A third only for code.
- **Body 17 to 18px on a phone.** 16 is the floor. Below that is a decision to be unreadable.
- **Measure 45 to 75 characters.** Set `max-width: 60ch` on paragraphs instead of a pixel width, so the line length survives a font change.
- **One accent.** It marks the action you want taken. Three accents means the eye has nothing to follow.
- **A light version is the dark design recoloured, not redrawn.** Same layout, same weights, same shadow direction, same illustration, different palette. If the light version needed new drawings, it is a second design, and the mismatch shows the moment someone toggles it.
- **A set of cards carries the same visual weight.** One card with a big 3D scene next to two flat ones looks broken, even when each card is fine alone. Balance mass, not pixel count: the busy card gets more padding and a quieter background, not a bigger picture.
- **Edge glow is medium.** You should be able to see it and not be able to point at where it ends. A visible start and stop means too strong; nothing visible on a dark card means too weak. A 1px bright top edge plus roughly 40px of soft spread is usually the whole recipe.
- **Blur alone is not glass.** Real glass bends what is behind it: a bright inner top border, a rim at the corners, a soft shadow underneath, and something with contrast behind it to bend. If refraction is not possible, ship a solid frosted panel and stop calling it glass. The word is what makes it look fake.
- **Depth is hierarchy, not decoration.** One object in focus, one light direction, one shadow. A hero with one well lit object reads as expensive; six props read as a student scene.
- **Everything that enters eases.** Linear entry reads as broken, because nothing in the world arrives at a constant speed. Ease-out to arrive, ease-in to leave. `cubic-bezier(0.22, 1, 0.36, 1)` is a safe default for arrivals.
- **Stagger 60 to 120ms.** A 500ms stagger makes a page feel slow even when every item is fast.
- **Motion follows the scroll or ignores it.** An element drifting up while the page moves down is a fight, and it loses: it reads as lag.
- **Four widths, four compositions.** 360, 768, 1024, 1440. A single column at 1440 is a page that never used the screen; four columns at 360 is a page that never met a thumb. 1024 is a tablet held sideways and it is where a two column layout usually breaks, so it gets its own pass rather than being assumed from its neighbours.
- **A section that only works at one width is not finished.** The wide version has to hold its measure and the narrow one has to hold its touch targets, and both are decisions.
- **It sizes itself without being asked.** Never ask about breakpoints, devices, or a mobile version. The page responds because that is the job, not because someone chose it.
- **1024 is its own design.** Two columns at 1024 either get a narrower measure or they stop being two columns. Check which one your layout does, and whether the answer was chosen.
- **Touch has no hover.** Anything that appears on hover does not exist on a phone. The same content needs a visible state or a tap.
- **Images: correct size, modern format, `width` and `height` set, lazy below the fold.**
- **No invented numbers, logos, testimonials, names or avatars.** If the page needs proof and there is none, design around the gap instead of filling it with fiction.

## The two tests

**The cover test.** Cover the logo and the product name. If the page could belong to any product in the category, it is a template.

**The squint test.** Blur the page until the text is unreadable. If it turns into three equal grey rectangles stacked evenly, there is no hierarchy, and the page has no argument.

## Marks of a machine-made page

1. Everything centred
2. Three equal cards with the same icon in three colours
3. The purple to blue gradient hero
4. Emoji as icons
5. A big number nobody counted
6. A heading that could belong to any product
7. Even spacing everywhere, no hierarchy
8. The default drop shadow
9. A card grid with nothing to justify it
10. Lorem, or text that describes the layout
11. A testimonial from nobody
12. "Learn more" on every card
13. An icon in a rounded square above every heading
14. Glow on everything
15. A hero that fills the screen with nothing in it
16. An animation on every element
17. 01, 02, 03 with no sequence
18. A footer of links to nowhere
19. One word in the headline in another colour
20. An all-caps label above every heading
21. A row of small facts joined with middle dots
22. Monospace for every small label
23. A near-black page with one bright accent
24. An arrow after every link

Each mark, and the fix for it, is in `webdesign-skill/references/anti-patterns.md`.

## What to read when files are available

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

Generated from the folder by build.py. Edit the folder, then run build.py again.
