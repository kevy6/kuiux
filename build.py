#!/usr/bin/env python3
"""Build the portable versions of the web design skill.

Reads the folder in webdesign-skill/ and writes three things beside it:

    webdesign.md        the single portable file, for a custom instructions box
    AGENTS.md           the short root file, for a project root
    kuiux/data/         the copy the installed CLI reads, so pip install works

Run it from the folder that holds webdesign-skill/:

    python3 build.py

Do not edit webdesign.md or AGENTS.md by hand. The next run overwrites them.
Edit the folder, then run this again.
"""

import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FOLDER = ROOT / "webdesign-skill"

# The rules from taste.md that change the most decisions, by their bold title.
# If a title disappears from taste.md, the build fails instead of going stale.
CORE = [
    "Pick one unit and stay on it.",
    "Two gaps, not six.",
    "A heading sits closer to its own text than to what came before.",
    "Two families.",
    "Body 17 to 18px on a phone.",
    "Measure 45 to 75 characters.",
    "One accent.",
    "A light version is the dark design recoloured, not redrawn.",
    "A set of cards carries the same visual weight.",
    "Edge glow is medium.",
    "Blur alone is not glass.",
    "Depth is hierarchy, not decoration.",
    "Everything that enters eases.",
    "Stagger 60 to 120ms.",
    "Motion follows the scroll or ignores it.",
    "Four widths, four compositions.",
    "A section that only works at one width is not finished.",
    "It sizes itself without being asked.",
    "1024 is its own design.",
    "Touch has no hover.",
    "Images: correct size, modern format, `width` and `height` set, lazy below the fold.",
    "No invented numbers, logos, testimonials, names or avatars.",
]


# The six rules as one line each, for the root file. Checked against the count
# of rules found in SKILL.md, so a seventh rule fails the build.
AGENTS_ONE = [
    "Three references minimum, deconstructed into numbers before any code.",
    "Study lane: deconstruct and rebuild the technique, take no code and no asset. Reuse lane: only with an explicit licence, credit kept, licence recorded.",
    "Render at 360, 768, 1024 and 1440, and look at all four before saying done.",
    "One motion idea with correct easing and timing. Delete the other four.",
    "No invented numbers, logos, testimonials, names or placeholders.",
    "Smooth on a mid-range phone without deleting what made the page worth looking at.",
]


def read(path):
    if not path.exists():
        sys.exit(f"missing file: {path}")
    return path.read_text(encoding="utf-8")


def section(text, heading):
    match = re.search(rf"^## {re.escape(heading)}\s*$", text, re.M)
    if not match:
        sys.exit(f"missing section: {heading}")
    rest = text[match.end():]
    nxt = re.search(r"^## ", rest, re.M)
    return (rest[: nxt.start()] if nxt else rest).strip()


def description(text):
    match = re.search(r"^description:\s*(.+)$", text, re.M)
    return match.group(1).strip() if match else ""


def rule_blocks(rules):
    pattern = re.compile(r"\*\*(\d)\. ([^*]+)\*\*\s*(.*?)(?=\n\*\*\d\. |\Z)", re.S)
    blocks = []
    for number, title, body in pattern.findall(rules):
        body = " ".join(body.split())
        first = re.split(r"(?<=[a-z]\.)\s", body, maxsplit=1)[0] if body else ""
        blocks.append((number, title.strip(), body, first.strip()))
    if len(blocks) != 6 or len(AGENTS_ONE) != 6:
        sys.exit(f"expected 6 rules, found {len(blocks)} in SKILL.md and {len(AGENTS_ONE)} one-liners")
    return blocks


def core_rules(taste):
    lines = {}
    for line in taste.splitlines():
        match = re.match(r"^- \*\*(.+?)\*\*", line)
        if match:
            lines[match.group(1).strip()] = line.strip()
    missing = [title for title in CORE if title not in lines]
    if missing:
        sys.exit("titles not found in taste.md: " + "; ".join(missing))
    return [lines[title] for title in CORE]


def anti_patterns(anti):
    tests = ""
    marker = "Two tests before the list."
    if marker in anti:
        start = anti.index(marker) + len(marker)
        end = anti.index("\n## 1.")
        tests = anti[start:end].strip()
    titles = re.findall(r"^## (\d+)\. (.+)$", anti, re.M)
    if len(titles) < 10:
        sys.exit("anti-patterns.md looks wrong: fewer than 10 marks found")
    return tests, titles


def copy_skill():
    """Refresh kuiux/data, the copy the installed CLI reads."""
    data = ROOT / "kuiux" / "data"
    folder = data / FOLDER.name
    if folder.exists():
        shutil.rmtree(folder)
    shutil.copytree(FOLDER, folder)
    shutil.copy2(ROOT / "AGENTS.md", data / "AGENTS.md")
    return sum(1 for path in folder.rglob("*") if path.is_file()) + 1


def main():
    skill = read(FOLDER / "SKILL.md")
    taste = read(FOLDER / "references" / "taste.md")
    anti = read(FOLDER / "references" / "anti-patterns.md")

    rules = section(skill, "Rules")
    order = section(skill, "Order of work")
    files = section(skill, "Files")
    blocks = rule_blocks(rules)
    core = core_rules(taste)
    tests, titles = anti_patterns(anti)

    lane_test = next(
        (line.strip() for line in rules.splitlines() if line.startswith("The test that separates them")),
        "",
    )
    width_line = next(
        (sentence.strip() for sentence in re.split(r"(?<=\.)\s+", rules)
         if sentence.strip().startswith("A section that only works at one width")),
        "",
    )

    portable = [
        "# Web design",
        "",
        description(skill),
        "",
        "This is the portable version. The full version is a folder of files, and the detail lives there. If the place you are working can read files, read `webdesign-skill/SKILL.md` and the files in `webdesign-skill/references/` instead of this page. If it cannot, this page is enough to build a page that does not look machine-made.",
        "",
        "## The six rules",
        "",
        rules,
        "",
        "## Order of work",
        "",
        order,
        "",
        "## Rules that change the most decisions",
        "",
        "\n".join(core),
        "",
        "## The two tests",
        "",
        tests,
        "",
        "## Marks of a machine-made page",
        "",
        "\n".join(f"{number}. {title}" for number, title in titles),
        "",
        "Each mark, and the fix for it, is in `webdesign-skill/references/anti-patterns.md`.",
        "",
        "## What to read when files are available",
        "",
        files,
        "",
        "Built from the folder by build.py. Edit the folder, then run build.py again.",
        "",
    ]

    agents = [
        "# Design rules",
        "",
        "Before writing layout, type, colour, motion or component code in this project, read `webdesign-skill/SKILL.md`. The short version:",
        "",
        "\n".join(f"{number}. **{title}** {line}" for (number, title, body, first), line in zip(blocks, AGENTS_ONE)),
        "",
        "## The two lanes",
        "",
        lane_test,
        "",
        "## Widths",
        "",
        "\n".join(
            line for line in core
            if line.startswith("- **Four widths") or line.startswith("- **A section that only works") or line.startswith("- **Touch has no hover")
        ),
        "",
        "## Before you call it done",
        "",
        "- Four screenshots, 360, 768, 1024 and 1440, looked at with your own eyes. No image, no done.",
        "- The page checked against `webdesign-skill/references/anti-patterns.md`.",
        "- No invented numbers, names, logos or testimonials anywhere on the page.",
        "- The page still usable with the motion stopped and the scene missing.",
        "",
        "Full detail, in `webdesign-skill/references/`: taste, process, where-to-look, fonts, 3d, blender, free-assets, components, bilingual, arabic, anti-patterns.",
        "",
        "Built from the folder by build.py. Edit the folder, then run build.py again.",
        "",
    ]

    (ROOT / "webdesign.md").write_text("\n".join(portable), encoding="utf-8")
    (ROOT / "AGENTS.md").write_text("\n".join(agents), encoding="utf-8")

    for name in ("webdesign.md", "AGENTS.md"):
        count = len((ROOT / name).read_text(encoding="utf-8").splitlines())
        print(f"{name}: {count} lines")

    print(f"kuiux/data: {copy_skill()} files")


if __name__ == "__main__":
    main()
