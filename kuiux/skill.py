"""Where the skill files are, and how to read them.

The same code runs from a clone, from `python -m kuiux`, and from an
installed wheel, so the folder is looked for in that order: the environment
variable first, then the copy that ships inside the package, then the
directory tree the code sits in, then the one you are standing in.
"""

import os

FOLDER = "webdesign-skill"
TEXT = (".md", ".html", ".css", ".js", ".txt", ".json", ".toml", ".yml")


class SkillMissing(Exception):
    """No skill folder was found."""


def _skill_root(path):
    """Return the skill folder under path, or None."""
    if not path:
        return None
    path = os.path.abspath(os.path.expanduser(path))
    if os.path.basename(path) == FOLDER and os.path.isfile(os.path.join(path, "SKILL.md")):
        return path
    if os.path.isfile(os.path.join(path, FOLDER, "SKILL.md")):
        return os.path.join(path, FOLDER)
    return None


def _walk_up(start):
    path = os.path.abspath(start)
    while True:
        found = _skill_root(path)
        if found:
            return found
        parent = os.path.dirname(path)
        if parent == path:
            return None
        path = parent


def find_skill():
    """The skill folder, or SkillMissing with the reason it is not there."""
    chosen = os.environ.get("KUIUX_SKILL_DIR")
    if chosen:
        found = _skill_root(chosen) or _walk_up(chosen)
        if found:
            return found
        raise SkillMissing(
            "KUIUX_SKILL_DIR is %s, which has no %s/SKILL.md" % (chosen, FOLDER)
        )

    here = os.path.dirname(os.path.abspath(__file__))
    # من نسخة المستودع أولا، ثم النسخة التي تشحن مع الحزمة، ثم المجلد الحالي.
    for start in (here, os.path.join(here, "data"), os.getcwd()):
        found = _walk_up(start)
        if found:
            return found

    raise SkillMissing(
        "no %s/SKILL.md here. Run kuiux from a clone of the repo, "
        "or set KUIUX_SKILL_DIR to one" % FOLDER
    )


def agents_file(skill_root):
    """AGENTS.md sits next to the skill folder, not inside it."""
    return os.path.join(os.path.dirname(skill_root), "AGENTS.md")


def text_files(skill_root):
    """Every file worth searching, in a stable order."""
    for base, folders, names in os.walk(skill_root):
        folders[:] = sorted(f for f in folders if not f.startswith("."))
        for name in sorted(names):
            if os.path.splitext(name)[1].lower() in TEXT:
                yield os.path.join(base, name)


def read_text(path):
    with open(path, "r", encoding="utf-8", errors="replace") as handle:
        return handle.read()


def rel_path(skill_root, path):
    return os.path.relpath(path, skill_root).replace(os.sep, "/")
