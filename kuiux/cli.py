"""أوامر kuiux، والصفحة التي تظهر عند تشغيله وحده.

كل ما هنا نص عادي ومكتبة بايثون القياسية وحدها. العربية تُقرأ من اليمين
إلى اليسار بينما أسماء الأوامر والمسارات لاتينية، فكل وصف عربي يأخذ
سطره تحت الأمر أو تحت المسار بدل أن يقف في عمود بجانبه.
"""

import os
import re
import shutil
import sys
import textwrap

from . import __version__
from .skill import SkillMissing, agents_file, find_skill, read_text, rel_path, text_files

OK = 0        # تم
REFUSED = 1   # رفض، أو بحث لم يجد شيئا
USAGE = 2     # أمر غير موجود، أو مجلد غير موجود، أو مجلد المهارة غير موجود

NAME = "KUiUx"
TAGLINE = "قواعد ومراجع وصفحات عربية، لبناء واجهات تُقرأ من اليمين إلى اليسار."

COMMANDS = (
    ("install", "ينسخ مجلد المهارة وملف AGENTS.md إلى مشروع."),
    ("list", "القواعد الست، وكل ملف وما يصلح له."),
    ("fonts", "جدول الخطوط، العربية واللاتينية."),
    ("search", "يبحث عن كلمة أو أكثر في كل ملف، ويطبع الملف والسطر."),
)

ALIASES = {
    "تثبيت": "install",
    "قائمة": "list",
    "خطوط": "fonts",
    "بحث": "search",
}

HELP = {
    "install": (
        "الاستعمال: kuiux install [مجلد] [--force]",
        "ينسخ مجلد المهارة وملف AGENTS.md إلى المجلد المذكور، أو إلى المجلد الحالي.",
        "",
        "  --force   يستبدل مجلدا أو ملف AGENTS.md موجودا من قبل",
    ),
    "list": (
        "الاستعمال: kuiux list",
        "القواعد الست، ثم كل ملف في المهارة وما يصلح له.",
    ),
    "fonts": (
        "الاستعمال: kuiux fonts",
        "جدول الخطوط: العربية أولا، ثم اللاتينية التي تُزاوج معها.",
    ),
    "search": (
        "الاستعمال: kuiux search <كلمة> [كلمة ...]",
        "يطبع كل سطر فيه الكلمات كلها، بالملف ورقم السطر.",
        "",
        "مثال: kuiux search تباعد الأسطر",
    ),
}

RULE = re.compile(r"^\*\*(\d)\. (.+?)\*\*", re.M)
ENTRY = re.compile(r"^- `([^`]+)` (.+)$", re.M)
HEADING = re.compile(r"^## (.+)$", re.M)

# الشعار: حروف مصمتة بالخط المزدوج الذي تستخدمه أدوات اللافتات منذ ثلاثين
# سنة (ANSI Shadow). ستة أسطر، وكل سطر 42 حرفا بالضبط، وآخر سطر هو خط
# القاعدة. المسافات في آخر السطر لا تُحذف، وإلا اختلفت الأطوال واختلّ الاصطفاف.
ART = (
    "██╗  ██╗  ██╗  ██╗  ██╗   ██╗  ██╗  ██╗  ██╗",
    "██║ ██╔╝  ██║  ██║  ╚═╝   ██║  ██║  ╚██╗██╔╝",
    "█████╔╝   ██║  ██║  ██╗   ██║  ██║   ╚███╔╝ ",
    "██╔═██╗   ██║  ██║  ██║   ██║  ██║   ██╔██╗ ",
    "██║ ╚██╗  ╚█████╔╝  ██║   ╚█████╔╝  ██╔╝╚██╗",
    "╚═╝  ╚═╝   ╚════╝   ╚═╝    ╚════╝   ╚═╝  ╚═╝",
)

ART_WIDTH = len(ART[0])

if len({len(line) for line in ART}) != 1 or len(ART) != 6:
    raise ValueError("سطور الشعار ليست ستة سطور متساوية الطول")


def say(line=""):
    print(line)


def problem(message):
    print("kuiux: " + message, file=sys.stderr)


def width():
    """عرض الطرف، بين 20 و96 عمودا."""
    columns = os.environ.get("COLUMNS", "")
    if columns.isdigit():
        return max(20, min(int(columns), 96))
    try:
        return max(20, min(os.get_terminal_size(sys.stdout.fileno()).columns, 96))
    except (OSError, ValueError, AttributeError):
        return 80


def interactive():
    try:
        return sys.stdout.isatty()
    except (AttributeError, ValueError):
        return False


def wordmark(columns):
    """الاسم كحروف مصمتة على ستة أسطر، أو سطر واحد حين لا يتسع الطرف."""
    if interactive() and columns >= ART_WIDTH:
        return list(ART)
    return [NAME]


DIGITS = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")


def arabic_digits(value):
    """الأرقام التي يقرأها إنسان هندية، وما يقرأه آلة يبقى لاتينيا."""
    return str(value).translate(DIGITS)


def count_of(number, one, two, few, many):
    """صيغة العدد في العربية: واحد، اثنان، من ثلاثة إلى عشرة، ثم التمييز."""
    if number == 1:
        return one
    if number == 2:
        return two
    if 3 <= number <= 10:
        return "%s %s" % (arabic_digits(number), few)
    return "%s %s" % (arabic_digits(number), many)


def home(with_art=True):
    columns = width()
    if with_art:
        for line in wordmark(columns):
            say(line)
        say()
    for line in textwrap.wrap(TAGLINE, columns):
        say(line)
    say()
    say("الأوامر")
    for name, description in COMMANDS:
        say("  " + name)
        for line in textwrap.wrap(description, max(10, columns - 6)):
            say("      " + line)
    say()
    for line in textwrap.wrap("لمزيد عن أي أمر: kuiux install --help", columns):
        say(line)
    return OK


def usage(command):
    for line in HELP[command]:
        say(line)
    return OK


def section(text, heading):
    """نص قسم واحد تحت عنوان من مستويين."""
    match = re.search(r"^## %s\s*$" % re.escape(heading), text, re.M)
    if not match:
        return ""
    rest = text[match.end():]
    following = HEADING.search(rest)
    return (rest[: following.start()] if following else rest).strip()


def read_skill():
    try:
        return find_skill()
    except SkillMissing as reason:
        problem(str(reason))
        raise SystemExit(USAGE)


def command_list(argv):
    if argv and argv[0] in ("-h", "--help", "شرح"):
        return usage("list")
    if argv:
        problem("kuiux list لا يأخذ شيئا")
        return USAGE

    root = read_skill()
    text = read_text(os.path.join(root, "SKILL.md"))
    rules = RULE.findall(section(text, "القواعد"))
    files = [
        (path, " ".join(what.split()))
        for path, what in ENTRY.findall(section(text, "الملفات"))
    ]
    if not rules or not files:
        problem("SKILL.md لم يبق فيه قسم القواعد أو قسم الملفات")
        return USAGE

    columns = width()
    say("القواعد")
    for number, title in rules:
        for line in textwrap.wrap(
            title, max(10, columns),
            initial_indent="  %s  " % arabic_digits(number),
            subsequent_indent="     ",
        ):
            say(line)
    say()
    say("الملفات")
    for path, what in files:
        say("  " + path)
        for part in textwrap.wrap(what, max(10, columns - 6)):
            say("      " + part)
    return OK


def tables(text):
    """كل جدول ماركداون في الملف، مع عنوانه وسطر رؤوسه."""
    found = []
    for match in HEADING.finditer(text):
        rest = text[match.end():]
        following = HEADING.search(rest)
        body = rest[: following.start()] if following else rest
        rows = []
        for line in body.splitlines():
            line = line.strip()
            if not line.startswith("|"):
                if rows:
                    break
                continue
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            if all(set(cell) <= set("-: ") for cell in cells):
                continue
            rows.append(cells)
        if rows:
            found.append((match.group(1).strip(), rows))
    return found


def command_fonts(argv):
    if argv and argv[0] in ("-h", "--help", "شرح"):
        return usage("fonts")
    if argv:
        problem("kuiux fonts لا يأخذ شيئا")
        return USAGE

    root = read_skill()
    text = read_text(os.path.join(root, "references", "fonts.md"))
    sides = [table for table in tables(text) if table[0].split("،")[0] in ("العربية", "اللاتينية")]
    if not sides:
        problem("references/fonts.md لم يبق فيه جدول عربي أو لاتيني")
        return USAGE

    columns = width()
    families = 0
    for heading, rows in sides:
        say(heading)
        say()
        labels = rows[0]
        for row in rows[1:]:
            families += 1
            say("  " + row[0])
            for label, cell in zip(labels[1:], row[1:]):
                for line in hanging(label, cell, columns):
                    say(line)
            say()
    closing = (
        "كل العائلات هنا على جوجل فونتس برخصة مفتوحة. تحقق من الرخصة في صفحة "
        "العائلة قبل النشر، وقواعد المزاوجة في references/fonts.md."
    )
    for line in textwrap.wrap(closing, columns):
        say(line)
    return OK


def hanging(label, text, columns, indent=4):
    """سطر يبدأ بالعنوان، والباقي يصطف تحت النص لا تحت العنوان."""
    head = " " * indent + label + ": "
    return textwrap.wrap(
        text,
        width=max(10, columns),
        initial_indent=head,
        subsequent_indent=" " * len(head),
    )


def command_search(argv):
    if argv and argv[0] in ("-h", "--help", "شرح"):
        return usage("search")
    words = [word for word in argv if word != "--"]
    if not words:
        problem("اكتب كلمة واحدة على الأقل")
        problem("مثال: kuiux search تباعد الأسطر")
        return USAGE

    root = read_skill()
    wanted = [word.lower() for word in words]
    found = 0
    files = 0
    for path in text_files(root):
        hits = []
        for number, line in enumerate(read_text(path).splitlines(), 1):
            plain = line.lower()
            if all(word in plain for word in wanted):
                hits.append((number, line.strip()))
        if hits:
            files += 1
            found += len(hits)
            for number, line in hits:
                say("%s:%d: %s" % (rel_path(root, path), number, line))

    if not found:
        problem("لا سطر فيه كل هذه الكلمات: %s" % " ".join(words))
        problem("kuiux list يعرض الملفات التي جرى البحث فيها")
        return REFUSED

    say()
    say("%s في %s." % (
        count_of(found, "نتيجة واحدة", "نتيجتان", "نتائج", "نتيجة"),
        count_of(files, "ملف واحد", "ملفين", "ملفات", "ملفا"),
    ))
    return OK


def command_install(argv):
    if argv and argv[0] in ("-h", "--help", "شرح"):
        return usage("install")

    force = False
    target = None
    for argument in argv:
        if argument in ("-f", "--force"):
            force = True
        elif argument.startswith("-"):
            problem("خيار غير معروف: %s" % argument)
            problem("الخيار الوحيد هنا هو --force")
            return USAGE
        elif target is None:
            target = argument
        else:
            problem("مجلد واحد فقط: %s" % argument)
            return USAGE

    root = read_skill()
    target = os.path.abspath(os.path.expanduser(target or "."))
    if not os.path.isdir(target):
        problem("لا يوجد مجلد في %s" % target)
        problem("لم يُكتب شيء. مرّر مجلدا موجودا، أو شغّل kuiux install داخل المشروع")
        return USAGE

    source_agents = agents_file(root)
    if not os.path.isfile(source_agents):
        problem("ملف AGENTS.md غير موجود بجانب مجلد المهارة")
        problem("لم يُكتب شيء. شغّل kuiux من نسخة كاملة من المستودع")
        return USAGE

    folder = os.path.join(target, os.path.basename(root))
    agents = os.path.join(target, "AGENTS.md")
    taken = [path for path in (folder, agents) if os.path.exists(path)]
    if taken and not force:
        for path in taken:
            problem("موجود من قبل: %s" % path)
        problem("لم يُكتب شيء. kuiux install --force يستبدلها")
        return REFUSED

    written = []
    if os.path.isdir(folder):
        shutil.rmtree(folder)
    elif os.path.exists(folder):
        os.remove(folder)
    shutil.copytree(root, folder)
    shutil.copyfile(source_agents, agents)

    for base, folders, names in os.walk(folder):
        folders.sort()
        for name in sorted(names):
            written.append(rel_path(target, os.path.join(base, name)))
    written.append("AGENTS.md")

    say("نُسخ إلى %s" % target)
    for path in written:
        say("  " + path)
    say()
    say("%s. ابدأ من %s/SKILL.md."
        % (count_of(len(written), "ملف واحد", "ملفان", "ملفات", "ملفا"),
           os.path.basename(root)))
    return OK


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv:
        return home()
    if argv[0] in ("-h", "--help", "مساعدة"):
        return home(with_art=False)
    if argv[0] in ("-V", "--version", "إصدار"):
        say("kuiux %s" % __version__)
        return OK

    command, rest = argv[0], argv[1:]
    command = ALIASES.get(command, command)
    handlers = {
        "install": command_install,
        "list": command_list,
        "fonts": command_fonts,
        "search": command_search,
    }
    handler = handlers.get(command)
    if handler is None:
        problem('لا يوجد أمر باسم "%s"' % argv[0])
        problem("kuiux وحده يطبع الأوامر الأربعة")
        return USAGE
    return handler(rest)


if __name__ == "__main__":
    sys.exit(main())
