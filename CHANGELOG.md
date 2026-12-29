# Changelog

What changed, release by release. Dates are the day the release was tagged.

## 1.0.0, 29 December 2026

First release.

**The rules.** Six in `webdesign-skill/SKILL.md`, with the order of work and what to read before the first line of layout code.

**The references.** Twelve files: brief, taste, process, where to look, components, anti-patterns, fonts, Arabic, bilingual, 3D, Blender, free assets.

**The pages.** Three, each a different kind of page, each carried to four rendered widths with the images in `docs/`: a hero for a sprite sheet cutter on paper, a magazine cover in Arabic built on the dot, and a settings screen.

**The type.** Five font files, all under the SIL Open Font License, all self-hosted in `examples/fonts/` and listed in `examples/fonts/LICENSES.md`.

**The build.** `build.py` writes `webdesign.md` and `AGENTS.md` from the folder and stops if a rule title or the rule count changed, so the two portable files cannot drift from the references.
