"""Tests for the kuiux command line. Standard library only.

    python3 -m unittest discover -s tests
"""

import io
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from kuiux import cli  # noqa: E402


def run(*argv, **environment):
    """Run a command with its output captured, and return code, out and err."""
    out = io.StringIO()
    err = io.StringIO()
    saved = {key: os.environ.get(key) for key in environment}
    os.environ.update({key: str(value) for key, value in environment.items()})
    try:
        with redirect_stdout(out), redirect_stderr(err):
            code = cli.main(list(argv))
    finally:
        for key, value in saved.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value
    return code, out.getvalue(), err.getvalue()


def widest(text):
    return max(len(line) for line in text.splitlines())


class Home(unittest.TestCase):
    def test_prints_the_name_and_the_commands(self):
        code, out, err = run(COLUMNS=80)
        self.assertEqual(code, 0)
        self.assertEqual(err, "")
        for letter in ("K", "U", "i", "U", "x"):
            self.assertIn(" %s " % letter, out)
        self.assertIn("Web design rules", out)
        for name in ("install", "list", "fonts", "search"):
            self.assertIn(name, out)

    def test_fits_eighty_columns(self):
        _, out, _ = run(COLUMNS=80)
        self.assertLessEqual(widest(out), 80)

    def test_fits_forty_columns(self):
        _, out, _ = run(COLUMNS=40)
        self.assertLessEqual(widest(out), 40)

    def test_one_box_when_there_is_no_room_for_five(self):
        _, out, _ = run(COLUMNS=20)
        self.assertIn("KUiUx", out)
        self.assertLessEqual(widest(out), 20)

    def test_falls_back_when_there_is_no_terminal(self):
        _, out, _ = run(COLUMNS="")
        self.assertIn("Web design rules", out)
        self.assertLessEqual(widest(out), 80)

    def test_version(self):
        code, out, _ = run("--version")
        self.assertEqual(code, 0)
        self.assertIn("kuiux ", out)

    def test_unknown_command(self):
        code, out, err = run("fontz")
        self.assertEqual(code, 2)
        self.assertEqual(out, "")
        self.assertIn("no command called", err)


class Listing(unittest.TestCase):
    def test_lists_the_six_rules_and_the_files(self):
        code, out, _ = run("list")
        self.assertEqual(code, 0)
        self.assertIn("Rules", out)
        self.assertIn("6  ", out)
        self.assertIn("references/taste.md", out)
        self.assertIn("examples/hero.html", out)

    def test_fits_forty_columns(self):
        _, out, _ = run("list", COLUMNS=40)
        self.assertLessEqual(widest(out), 40)


class Fonts(unittest.TestCase):
    def test_prints_both_sides(self):
        code, out, _ = run("fonts")
        self.assertEqual(code, 0)
        self.assertIn("Latin", out)
        self.assertIn("Arabic", out)
        self.assertIn("Inter", out)
        self.assertIn("Alexandria", out)
        self.assertIn("IBM Plex Sans Arabic", out)

    def test_fits_forty_columns(self):
        _, out, _ = run("fonts", COLUMNS=40)
        self.assertLessEqual(widest(out), 40)


class Search(unittest.TestCase):
    def test_finds_a_word_with_the_file_and_the_line(self):
        code, out, _ = run("search", "stagger")
        self.assertEqual(code, 0)
        first = out.splitlines()[0]
        self.assertRegex(first, r"^[A-Za-z0-9/._-]+\.(md|html):\d+: \S")
        self.assertIn("lines in", out)

    def test_every_word_must_be_on_the_line(self):
        code, out, _ = run("search", "stagger", "zucchini")
        self.assertEqual(code, 1)
        self.assertEqual(out, "")

    def test_says_so_when_nothing_matches(self):
        code, out, err = run("search", "zucchini")
        self.assertEqual(code, 1)
        self.assertEqual(out, "")
        self.assertIn("nothing has all of", err)


class Install(unittest.TestCase):
    def test_copies_the_folder_and_agents(self):
        with tempfile.TemporaryDirectory() as project:
            code, out, _ = run("install", project)
            self.assertEqual(code, 0)
            self.assertTrue(os.path.isfile(os.path.join(project, "AGENTS.md")))
            self.assertTrue(
                os.path.isfile(os.path.join(project, "webdesign-skill", "SKILL.md"))
            )
            self.assertTrue(
                os.path.isfile(
                    os.path.join(project, "webdesign-skill", "references", "taste.md")
                )
            )
            self.assertIn("installed into " + project, out)
            self.assertIn("AGENTS.md", out)

    def test_refuses_to_overwrite(self):
        with tempfile.TemporaryDirectory() as project:
            run("install", project)
            code, out, err = run("install", project)
            self.assertEqual(code, 1)
            self.assertEqual(out, "")
            self.assertIn("already there", err)
            self.assertIn("--force", err)

    def test_force_replaces(self):
        with tempfile.TemporaryDirectory() as project:
            run("install", project)
            with open(os.path.join(project, "AGENTS.md"), "w", encoding="utf-8") as f:
                f.write("mine\n")
            code, _, _ = run("install", project, "--force")
            self.assertEqual(code, 0)
            with open(os.path.join(project, "AGENTS.md"), encoding="utf-8") as f:
                self.assertNotEqual(f.read(), "mine\n")

    def test_no_such_directory(self):
        code, out, err = run("install", "/no/such/project/here")
        self.assertEqual(code, 2)
        self.assertEqual(out, "")
        self.assertIn("no directory at", err)

    def test_current_directory_by_default(self):
        with tempfile.TemporaryDirectory() as project:
            here = os.getcwd()
            os.chdir(project)
            try:
                code, _, _ = run("install")
            finally:
                os.chdir(here)
            self.assertEqual(code, 0)
            self.assertTrue(os.path.isfile(os.path.join(project, "AGENTS.md")))


class Wording(unittest.TestCase):
    def test_no_emoji_no_em_dash_no_exclamation(self):
        for argv in ([], ["list"], ["fonts"], ["search", "radius"]):
            _, out, err = run(*argv)
            for text in (out, err):
                self.assertNotIn("\u2014", text)
                self.assertNotIn("!", text)
                self.assertTrue(all(ord(character) < 0x2600 for character in text))


if __name__ == "__main__":
    unittest.main()
