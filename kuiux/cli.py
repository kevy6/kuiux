"""The four commands, and the page you get when you run kuiux on its own.

Everything here is plain text and the standard library. The output is meant
to be read in a narrow terminal, in a wide one, and in a file, so the width
is measured rather than assumed and no colour is used at all.
"""

import argparse
import os
import re
import shutil
import sys
import textwrap

from . import __version__
from .skill import SkillMissing, agents_file, find_skill, read_text, rel_path, text_files

OK = 0        # done
REFUSED = 1   # a refusal, or a search that found nothing
USAGE = 2     # a command that does not exist, a directory that does not, no skill

NAME = "KUiUx"
TAGLINE = "Web design rules, references and three worked pages for coding tools."

COMMANDS = (
    ("install [target]", "Copy the skill and AGENTS.md into a project"),
    ("list", "The six rules, and every file with what it is for"),
    ("fonts", "The font table, Latin and Arabic"),
    ("search <words>", "Find words in every file, with the file and the line"),
)

RULE = re.compile(r"^\*\*(\d)\. (.+?)\*\*", re.M)
ENTRY = re.compile(r"^- `([^`]+)` (.+)$", re.M)
HEADING = re.compile(r"^## (.+)$", re.M)


def say(line=""):
    print(line)


def problem(message):
    print("kuiux: " + message, file=sys.stderr)


def width():
    """The terminal width, held between 20 and 96 columns."""
    columns = os.environ.get("COLUMNS", "")
    if columns.isdigit():
        return max(20, min(int(columns), 96))
    try:
        return max(20, min(os.get_terminal_size(sys.stdout.fileno()).columns, 96))
    except (OSError, ValueError, AttributeError):
        return 80


def box():
    """Box drawing characters, or their ASCII stand-ins on a console that
    cannot print them."""
    marks = {
        "h": "\u2500", "v": "\u2502", "tl": "\u250c", "tm": "\u252c",
        "tr": "\u2510", "bl": "\u2514", "bm": "\u2534", "br": "\u2518",
    }
    try:
        "".join(marks.values()).encode(sys.stdout.encoding or "utf-8")
    except (UnicodeEncodeError, LookupError):
        marks = {key: "+" for key in marks}
        marks["h"] = "-"
        marks["v"] = "|"
    return marks


def wordmark(columns):
    """The name, one letter to a box, and smaller when there is less room."""
    marks = box()
    letters = list(NAME)
    across = len(letters) * 4 + 1
    if columns >= across:
        cells = [marks["h"] * 3 for _ in letters]
        return [
            marks["tl"] + marks["tm"].join(cells) + marks["tr"],
            marks["v"] + marks["v"].join(" %s " % letter for letter in letters) + marks["v"],
            marks["bl"] + marks["bm"].join(cells) + marks["br"],
        ]
    if columns >= len(NAME) + 4:
        rule = marks["h"] * (len(NAME) + 2)
        return [
            marks["tl"] + rule + marks["tr"],
            marks["v"] + " " + NAME + " " + marks["v"],
            marks["bl"] + rule + marks["br"],
        ]
    return [NAME]


def hanging(label, text, columns, indent=4):
    """One line that starts with the label, wrapped so the rest lines up under
the text rather than under the label."""
    head = " " * indent + label + ": "
    return textwrap.wrap(
        text,
        width=max(10, columns),
        initial_indent=head,
        subsequent_indent=" " * len(head),
    )


def home():
    columns = width()
    for line in wordmark(columns):
        say(line)
    say()
    for line in textwrap.wrap(TAGLINE, columns):
        say(line)
    say()
    say("Commands")
    names = [name for name, _ in COMMANDS]
    room = max(len(name) for name in names)
    for name, text in COMMANDS:
        line = "  " + name.ljust(room) + "   " + text + "."
        if columns >= 60 and len(line) <= columns:
            say(line)
        else:
            say("  " + name)
            for part in textwrap.wrap(text + ".", max(10, columns - 6)):
                say("      " + part)
    say()
    for line in textwrap.wrap("kuiux <command> --help shows the options.", columns):
        say(line)
    return OK


def section(text, heading):
    """The body under one ## heading."""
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
    parser = argparse.ArgumentParser(
        prog="kuiux list",
        description="The six rules, and every file with what it is for.",
    )
    parser.parse_args(argv)

    root = read_skill()
    text = read_text(os.path.join(root, "SKILL.md"))
    rules = RULE.findall(section(text, "Rules"))
    files = [
        (path, " ".join(what.split()))
        for path, what in ENTRY.findall(section(text, "Files"))
    ]
    if not rules or not files:
        problem("SKILL.md has no Rules or no Files section any more")
        return USAGE

    columns = width()
    say("Rules")
    for number, title in rules:
        for line in textwrap.wrap(
            title, max(10, columns),
            initial_indent="  %s  " % number,
            subsequent_indent="     ",
        ):
            say(line)
    say()
    say("Files")
    room = max(len(path) for path, _ in files)
    for path, what in files:
        if columns >= 64:
            line = "  " + path.ljust(room) + "   " + what
            if len(line) <= columns:
                say(line)
                continue
        say("  " + path)
        for part in textwrap.wrap(what, max(10, columns - 6)):
            say("      " + part)
    return OK


def tables(text):
    """Every markdown table in the file, with its heading and header row."""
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
    parser = argparse.ArgumentParser(
        prog="kuiux fonts",
        description="The font table, the Latin side and the Arabic side.",
    )
    parser.parse_args(argv)

    root = read_skill()
    text = read_text(os.path.join(root, "references", "fonts.md"))
    sides = [table for table in tables(text) if table[0].split(",")[0] in ("Latin", "Arabic")]
    if not sides:
        problem("references/fonts.md has no Latin or Arabic table any more")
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
                for line in hanging(label.lower(), cell, columns, indent=4):
                    say(line)
            say()
    closing = (
        "%d families, all on Google Fonts. Check the licence on the family page "
        "before you ship, and read references/fonts.md for the pairing rules." % families
    )
    for line in textwrap.wrap(closing, columns):
        say(line)
    return OK


def command_search(argv):
    parser = argparse.ArgumentParser(
        prog="kuiux search",
        description="Find words in every file of the skill.",
    )
    parser.add_argument("words", nargs="+", metavar="word", help="one word or more, all of which must be on the line")
    args = parser.parse_args(argv)

    root = read_skill()
    wanted = [word.lower() for word in args.words]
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
        problem("nothing has all of: %s" % " ".join(args.words))
        problem("kuiux list names the files that were searched")
        return REFUSED

    say()
    say("%d %s in %d %s." % (
        found, "line" if found == 1 else "lines",
        files, "file" if files == 1 else "files",
    ))
    return OK


def command_install(argv):
    parser = argparse.ArgumentParser(
        prog="kuiux install",
        description="Copy the skill folder and AGENTS.md into a project.",
    )
    parser.add_argument("target", nargs="?", default=".", help="the project directory, the current one by default")
    parser.add_argument("-f", "--force", action="store_true", help="replace a skill folder or AGENTS.md that is already there")
    args = parser.parse_args(argv)

    root = read_skill()
    target = os.path.abspath(os.path.expanduser(args.target))
    if not os.path.isdir(target):
        problem("no directory at %s" % target)
        problem("nothing written. Pass a directory that exists, or run kuiux install inside the project")
        return USAGE

    source_agents = agents_file(root)
    if not os.path.isfile(source_agents):
        problem("AGENTS.md is missing next to the skill folder")
        problem("nothing written. Run kuiux from a full clone of the repo")
        return USAGE

    folder = os.path.join(target, os.path.basename(root))
    agents = os.path.join(target, "AGENTS.md")
    taken = [path for path in (folder, agents) if os.path.exists(path)]
    if taken and not args.force:
        for path in taken:
            problem("already there: %s" % path)
        problem("nothing written. kuiux install --force replaces them")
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

    say("installed into %s" % target)
    for path in written:
        say("  " + path)
    say()
    say("%d files. Read %s/SKILL.md first."
        % (len(written), os.path.basename(root)))
    return OK


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] in ("-h", "--help", "help"):
        return home()
    if argv[0] in ("-V", "--version", "version"):
        say("kuiux %s" % __version__)
        return OK

    command, rest = argv[0], argv[1:]
    handlers = {
        "install": command_install,
        "list": command_list,
        "fonts": command_fonts,
        "search": command_search,
    }
    handler = handlers.get(command)
    if handler is None:
        problem('no command called "%s"' % command)
        problem("kuiux on its own prints the four commands")
        return USAGE
    return handler(rest)


if __name__ == "__main__":
    sys.exit(main())
