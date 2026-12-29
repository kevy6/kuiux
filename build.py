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
    "اختر وحدة واحدة والزمها.",
    "فراغان، لا ستة.",
    "العنوان أقرب إلى نصه منه إلى ما قبله.",
    "عائلتان.",
    "نص المتن 17 إلى 18 بكسل على الهاتف.",
    "طول السطر 45 إلى 75 حرفا.",
    "لون واحد صارخ.",
    "النسخة الفاتحة هي التصميم الغامق بلوحة أخرى، لا مرسوم من جديد.",
    "مجموعة البطاقات تحمل الوزن البصري نفسه.",
    "توهج الحافة متوسط.",
    "الضبابية وحدها ليست زجاجا.",
    "العمق ترتيب هرمي، لا زخرفة.",
    "كل ما يدخل يتسارع بلطف.",
    "التتابع 60 إلى 120 مللي ثانية.",
    "الحركة تتبع التمرير أو تتجاهله.",
    "أربعة عروض، أربعة تكوينات.",
    "القسم الذي يعمل على عرض واحد لم ينته.",
    "تتجاوب دون أن تُسأل.",
    "1024 تصميم قائم بذاته.",
    "اللمس لا يعرف التحويم.",
    "الصور: مقاس صحيح، وصيغة حديثة، و`width` و`height` محددان، وتحميل مؤجل تحت الطية.",
    "لا أرقام ولا شعارات ولا شهادات ولا أسماء ولا صور أشخاص مُختلقة.",
]


# The six rules as one line each, for the root file. Checked against the count
# of rules found in SKILL.md, so a seventh rule fails the build.
AGENTS_ONE = [
    "ثلاثة مراجع عربية، مفككة إلى أرقام قبل أي كود.",
    "مسار الدراسة: فكّك وأعد البناء، بلا كود ولا أصل. مسار إعادة الاستخدام: برخصة صريحة، والحق محفوظ، والرخصة مسجلة.",
    "صوّر على 360 و768 و1024 و1440، وانظر إلى الأربعة قبل أن تقول انتهت.",
    "فكرة حركة واحدة بمنحنى صحيح وتوقيت صحيح. احذف الأربع الأخرى.",
    "لا أرقام ولا شعارات ولا شهادات ولا أسماء ولا نصوص بديلة مُختلقة.",
    "سلسة على هاتف متوسط بلا حذف ما جعل الصفحة تستحق النظر.",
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
    marker = "فحصان قبل القائمة."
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

    rules = section(skill, "القواعد")
    order = section(skill, "ترتيب العمل")
    files = section(skill, "الملفات")
    blocks = rule_blocks(rules)
    core = core_rules(taste)
    tests, titles = anti_patterns(anti)

    lane_test = next(
        (line.strip() for line in rules.splitlines() if line.startswith("الفحص الذي يفصل بينهما")),
        "",
    )
    width_line = next(
        (sentence.strip() for sentence in re.split(r"(?<=\.)\s+", rules)
         if sentence.strip().startswith("القسم الذي يعمل على عرض واحد")),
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
