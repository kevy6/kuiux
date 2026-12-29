# Changelog

What changed, release by release. Dates are the day the release was tagged.

## 1.1.0, 29 December 2026

The folder is also a command now.

- `kuiux`, a Python CLI over the skill: `install`, `list`, `fonts` and `search`, standard library only, one console script. It runs from a clone, from `python -m kuiux`, and from a wheel, on Python 3.8 and up, in a 40 column terminal or piped to a file.
- `kuiux install` copies the folder and `AGENTS.md` into a project, prints every path it wrote, and refuses to overwrite without `--force`.
- `kuiux search` prints `file:line: text` and exits 1 when nothing matches, so it works in a script.
- `pyproject.toml` and `MANIFEST.in` for the package, and `kuiux/data/`, the copy of the folder an installed `kuiux` installs from, written by `build.py` so it cannot drift from the folder.
- `tests/test_kuiux.py`, twenty tests over the four commands and the failure paths, run on every push on Python 3.8 and 3.12.
- README, README.ar.md and install.md carry the CLI and how to install it.

## 1.0.2, 29 December 2026

What a second read of the same files turned up.

- `fonts.md` made the licence claim in two paragraphs. It makes it once, next to the rule it belongs to.
- `brief.md` counted the note as seven lines when it is seven fields and a closing offer. Both are true now.
- `README.md` and `README.ar.md` said the settings table has six columns. It has four, and the one it drops at 360 is the location column.
- The hero's "How it works" link landed at the top of the page, where the reader already was. It lands on the spec row now, and the quiet link beside the button lands on the sheet.
- Rendering the hero in a laptop-sized window showed the filmstrip sitting on the sheet's caption and cutting it in half. The caption steps aside when the window is short, which is what it already did below 1000px wide.

## 1.0.1, 29 December 2026

Fixes from a cold read of the whole folder by someone who had not written it.

- `arabic.html` scrolled sideways at 360, the width this skill asks for. The subscribe block's grid item kept its intrinsic width, so the form pushed the page wide. Fixed, and the four widths are now 360, 768, 1024 and 1440 everywhere.
- `AGENTS.md` said three widths in two places and four in another, because the lines it is built from said three. `build.py` writes four in all three places now.
- The font licences ship with the fonts: one OFL text per family in `examples/fonts/`.
- Four stale counts: the rules and marks in `install.md`, the font count in `README.ar.md`, the font list in `CREDITS.md`, the field count in `brief.md`.
- `hero.html` had two links to nowhere and now both land on the page; the ruler's two labels read from the same constants as the canvas, so they cannot drift from the art.
- `settings.html` used a class it never defined, so a hidden table header showed, and its switch labels never followed the switch.
- Two sentences in `hero.md` described code that was not there.
- The contents in `arabic.html` was four links to the same place, and a link to a full poem the page does not have. It is a contents list now, and every link on the page lands somewhere real.
- The demo's device names and locations are neutral. Nothing personal is in the folder.
- `fonts.md` claims only the licence checks that were actually made.

## 1.0.0, 29 December 2026

First release.

**The rules.** Six in `webdesign-skill/SKILL.md`, with the order of work and what to read before the first line of layout code.

**The references.** Twelve files: brief, taste, process, where to look, components, anti-patterns, fonts, Arabic, bilingual, 3D, Blender, free assets.

**The pages.** Three, each a different kind of page, each carried to four rendered widths with the images in `docs/`: a hero for a sprite sheet cutter on paper, a magazine cover in Arabic built on the dot, and a settings screen.

**The type.** Five font files, all under the SIL Open Font License, all self-hosted in `examples/fonts/` and listed in `examples/fonts/LICENSES.md`.

**The build.** `build.py` writes `webdesign.md` and `AGENTS.md` from the folder and stops if a rule title or the rule count changed, so the two portable files cannot drift from the references.
