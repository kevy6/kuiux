# Web design

![A light page with a paper sprite sheet on a cutting mat, a selection frame around one frame, a lens resting on it, and a strip of cut frames under the sheet](docs/hero.png)

A folder of rules, references and three pages built all the way through, for making sites that look like someone who cares made them.

[العربية](README.ar.md)

## Why this exists

Three things go wrong on almost every page that gets built quickly. Nobody looked at a real reference first. Something was pasted in instead of understood. Nobody looked at the result.

Each one is cheap to avoid and expensive to notice later, and the third is the one that stings. The page was never opened at 360, so the button is 30px tall, the headline breaks in the wrong place, and the first person to see it is the client.

This folder is what I want read before layout code gets written. Not a component library and not a course. The decisions that should be made before the first line, the references that make those decisions concrete, and three pages carried all the way to four rendered widths, each a different kind of page, so the rules have something to point at.

## What is in it

| File | What it holds | Lines |
| --- | --- | --- |
| `webdesign-skill/SKILL.md` | The front door. Six rules, the order of work, what to read next. | 65 |
| `webdesign-skill/references/brief.md` | The questions to ask once, and the tables that turn a logo, a name and a subject into a palette, a mode, a type pairing and a layout. | 128 |
| `webdesign-skill/references/taste.md` | The rules themselves: space, type, colour, edges, depth, motion, weight, content. | 112 |
| `webdesign-skill/references/process.md` | The working loop step by step, with the worksheet for taking a reference apart into numbers. | 149 |
| `webdesign-skill/references/where-to-look.md` | Where to study first, by what each place is good for. | 66 |
| `webdesign-skill/references/components.md` | Whether a component belongs on this page, how to re-skin it if it does, and what goes wrong per component. | 206 |
| `webdesign-skill/references/anti-patterns.md` | Twenty-four shapes that make a page read as machine-made, and what to do instead. | 163 |
| `webdesign-skill/references/fonts.md` | Families that are free to ship, sorted by what each does to a page, and the rules for pairing them. | 109 |
| `webdesign-skill/references/arabic.md` | Right-to-left layout, Arabic type, font licensing. | 45 |
| `webdesign-skill/references/bilingual.md` | One site in two languages, built that way from the start. | 82 |
| `webdesign-skill/references/3d.md` | Which route to use for depth, the craft of lighting and materials, the phone budget. | 99 |
| `webdesign-skill/references/blender.md` | A custom asset from model to export, with the budgets that keep a phone happy. | 94 |
| `webdesign-skill/references/free-assets.md` | Models, textures, icons, illustrations and fonts that are free to ship, with the licence that applies. | 58 |
| `webdesign-skill/examples/hero.html` | A complete hero with real depth. One file, no network requests. | 588 |
| `webdesign-skill/examples/hero.md` | The nine decisions behind it, in order. | 62 |
| `webdesign-skill/examples/arabic.html` | A page in Arabic, right to left, with the direction, type, number and font rules applied. | 675 |
| `webdesign-skill/examples/arabic.md` | The idea behind it, the pairing and why, and the decisions in order. | 55 |
| `webdesign-skill/examples/settings.html` | A settings interface, where the component rules are visible. | 579 |
| `webdesign.md` | Everything above, compressed into one portable file for a paste box. Built from this folder by `build.py`. | 118 |
| `AGENTS.md` | The short version for a project root, built the same way. | 31 |
| `install.md` | The four install routes, in detail. | 51 |
| `kuiux/cli.py` | The command line: the banner, the four commands, and the width handling. | 364 |
| `webdesign-skill/CREDITS.md` | The sources whose thinking shaped this, and what was taken from each. | 11 |
| `CHANGELOG.md` | What changed in each release. | 53 |

Plain Markdown, three HTML files, five font files, and a build script with no dependencies.

## Install

Four routes, depending on what you are pasting into. `install.md` has the detail for each.

1. **A skills or rules folder.** Copy `webdesign-skill/` into it. This route gets everything, including the references and the example.
2. **A root `AGENTS.md`.** Copy `AGENTS.md` and the folder beside it. The file points into the folder, and the pointers are dead ends without it.
3. **A custom instructions box.** Paste `webdesign.md`. One file, about 115 lines, stands alone.
4. **A system prompt.** Paste `webdesign.md` at the top. If it can also read files, let it read `webdesign-skill/SKILL.md` and use the portable file as a summary.

`webdesign.md` and `AGENTS.md` are written out of the folder by `build.py`, so they cannot drift from it:

```bash
python3 build.py
```

It reads `SKILL.md`, `taste.md` and `anti-patterns.md` and rewrites both files. Standard library only. It fails loudly if a rule title or the rule count changed, so a stale file cannot be produced quietly. Editing either output by hand is pointless.

## The command line

`kuiux` is a small Python CLI over this folder, for when copying the files by hand is the slow part.

```bash
pip install git+https://github.com/kevy6/webdesign-skill
```

| Command | What it does |
| --- | --- |
| `kuiux` | The name, what this is, and the four commands |
| `kuiux install [target]` | Copies `webdesign-skill/` and `AGENTS.md` into a project |
| `kuiux list` | The six rules, and every file with what it is for |
| `kuiux fonts` | The font table, the Latin side and the Arabic side |
| `kuiux search <words>` | Every line that has all the words, with the file and the line number |

`install` prints every path it wrote, and refuses to touch a skill folder or an `AGENTS.md` that is already there unless you pass `--force`. `search` prints `file:line: text` and exits 1 when nothing matches, so it works inside a script.

No dependencies, Python 3.8 or newer, and it prints the same thing in a 40 column terminal as in a wide one. Exit codes: 0 done, 1 refused or nothing found, 2 a command that does not exist or a directory that does not. From a clone, `python3 -m kuiux` does the same without installing anything.

## Three pages, built all the way through

Three pages, three different jobs, and no shared look. Each one was rendered at 1440, 1024, 768 and 360 and looked at before it was called done.

### A hero, for a product

`webdesign-skill/examples/hero.html` is a hero for a sprite sheet cutter, a small tool that cuts a grid of animation frames out of one image.

The first version of it was the page this category always gets: a near-black background, one acid accent, a tracked all-caps eyebrow, a glowing object in the middle and three equal cards underneath. It was not ugly. It was the page everyone ships, and it could have belonged to any product on the internet.

The second version started from the subject instead. A sprite sheet is a piece of paper you print, cut and pin up, so the page is the table you cut it on: a cool paper surface with a graph grid, the tool's own ruler along the sheet's edge, a selection frame and a dashed cut line in the tool's accent, and a lens lying on the frame you are checking. Cover the wordmark and the page still says what the product is.

What that one idea decided, without any further styling:

- **The light comes from the top left, once.** The sheet's shadow, the lens's shadow and the strip's shadow all agree with it, and the lens gets a contact shadow where it touches the paper. That single decision is the difference between objects on a table and stickers on a background.
- **One accent does three related jobs.** Vermilion marks the primary button, the selection frame and the cut line. Nothing else on the page is coloured, so the eye has one thing to follow.
- **Type carries the composition.** The headline is 82px and the largest thing by a wide margin, so the right side does not need decoration to hold its weight.
- **One motion.** The page settles once in 900ms and then stops. No scroll effects, no parallax, nothing moving behind the text.
- **Two fonts, both self-hosted under the OFL.** Subset, preloaded, no third-party request.

![The same page at 360, 768, 1024 and 1440 pixels wide, four different compositions](docs/widths.png)

Four widths, rendered and looked at: 360, 768, 1024, 1440. At 360 the sheet moves below the copy and the facts stack into a column; at 768 the copy goes full width and the object follows it; at 1024 the two columns come back with a narrower measure; at 1440 the sheet gets the air it needs. Each one was a decision, not a scale factor.

`webdesign-skill/examples/hero.md` walks through all nine decisions in order, and `webdesign-skill/references/anti-patterns.md` has the twenty-four marks the first version was carrying.

### A page in Arabic

![An Arabic magazine cover on paper, with a huge headline ending in a blue dot, a strip of five letters with their dot counts, a poem and a contents list](docs/arabic.png)

نقطة, a quarterly of very short Arabic poems published in Cairo. The magazine and its poets are invented, and the page says so in its footer. Everything else is a real editorial decision.

The idea belongs to the language. ب ت ث ن ي share one body, and the dots above and below are what make them five different letters, so the dot is the page's whole graphic system: the cover headline ends in one, the five letters sit in a strip with their counts, and the contents numbers carry the same accent. One idea, used four times, never explained twice.

What it demonstrates, rule by rule:

- `lang="ar"` and `dir="rtl"` on the html element, and not one physical direction property in the CSS. Everything is `padding-inline`, `inset-inline-start`, `border-inline-start`, `text-align: start`, and the one Latin run, the email address, is isolated with `unicode-bidi: isolate`.
- Numbers go through `Intl.NumberFormat('ar-EG')`, with Arabic-Indic digits already in the markup as the fallback, so the page reads with script off.
- Leading at 1.9 for body and 2.1 for the poem, no letter-spacing, no fake italic, and display leading at 1.24 because the marks collide below that.
- Alexandria for display and IBM Plex Sans Arabic for text, both chosen from the specimen pages at the sizes they are used, and both self-hosted, under the OFL, and listed in `examples/fonts/LICENSES.md`. The reason for each is one line in `examples/arabic.md`.
- One motion: the cover settles once, in 700ms, with a 90ms stagger. Nothing else on the page moves.

The first version of this page was a manuscript facsimile: folio frame, ruled baseline, rubricated opening line, marginal note, Noto Naskh under Noto Kufi. It was correct, and it read as an old book, which is not what a magazine looks like now. `examples/arabic.md` lists what replaced it and why.

### A settings interface

![A settings screen with a section rail, form rows, toggles, a device table and a danger zone](docs/settings.png)

A settings screen for a file sync tool. The opposite kind of page to a hero: no display type, no object, no depth, nothing to look at twice. It is rows.

What it demonstrates is `references/components.md`, applied: every control built from the page's tokens (36px fields, 8px radius, one accent, one focus ring), a toggle made of a checkbox and two spans with no library, a table that drops the location column at 360 instead of squeezing four, a locked control that says why it is locked, a danger zone that looks different from everything else on purpose, and exactly one primary button. The only motion is 160ms on a colour.

## The rules

Six, short enough to remember. `webdesign-skill/references/taste.md` has the rest with the numbers.

1. **Look before you build.** Three references, taken apart into real values: the grid, the spacing unit, the type sizes, the palette, the radius, the shadow, every motion with its duration and easing. If you cannot fill the worksheet, you have not looked.
2. **Study, or reuse, never a mix.** A site is material to learn a technique from. A licensed component can be taken as is. If you cannot point at a licence line for the thing you took, the code has to be yours.
3. **Screenshot it, then look at it.** No image, no done. Four widths, saved, next to the reference. A layout you have not seen is a layout you do not know.
4. **One effect, done properly.** One motion idea with the right easing and restraint beats five that half work. If the page has a tilt card, a magnetic button, a scramble text, a parallax and a marquee, delete four.
5. **No invented content.** No fake statistics, no invented client logos, no lorem ipsum, no placeholder people. An empty space is honest. A fake number is a lie in a nice font.
6. **It has to run on a weak phone.** Smooth on a mid-range Android over a slow connection, reached by fixing what is heavy, not by deleting the section that made the page worth looking at.

## What it will not do

- Ask about breakpoints, devices, or whether you want a mobile version. Responsive is the job.
- Copy a design's code and call it yours. The technique is fair game, the file is not.
- Ship a page nobody rendered.
- Fill a gap in the content with something it made up.

## Licence

MIT, copyright 2026 Kevy. See `LICENSE`.

The fonts in `webdesign-skill/examples/fonts/` are under the SIL Open Font License: Bricolage Grotesque by Mathieu Triay, Inter by Rasmus Andersson, Alexandria by the Alexandria Project Authors, and IBM Plex Sans Arabic by IBM. The licence table is in `examples/fonts/LICENSES.md`.

Version 1.1.0, December 2026. What each release changed is in `CHANGELOG.md`.

`CREDITS.md` names the sources whose thinking shaped the rules, with what was taken from each and what was rewritten.
