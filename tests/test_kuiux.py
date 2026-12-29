"""اختبارات سطر أوامر kuiux. بمكتبة بايثون القياسية وحدها.

    python3 -m unittest discover -s tests
"""

import io
import os
import re
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from kuiux import cli  # noqa: E402


def run(*argv, **environment):
    """شغّل أمرا والتقط خرجه، وأعد الرمز والخارج والخطأ."""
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


class Terminal(unittest.TestCase):
    """الطرف الذي يراه إنسان، والطرف الذي لا يراه."""

    def setUp(self):
        self.interactive = cli.interactive
        cli.interactive = lambda: True

    def tearDown(self):
        cli.interactive = self.interactive

    def test_the_wordmark_is_six_even_lines(self):
        art = cli.wordmark(80)
        self.assertEqual(len(art), 6)
        self.assertEqual(len({len(line) for line in art}), 1, "سطور الشعار غير متساوية")
        for line in art:
            self.assertEqual(len(line), cli.ART_WIDTH)
        self.assertLessEqual(cli.ART_WIDTH, 44)
        self.assertEqual(art, list(cli.ART))

    def test_plain_when_the_terminal_is_too_narrow(self):
        self.assertEqual(cli.wordmark(30), [cli.NAME])

    def test_the_art_is_only_for_the_bare_command(self):
        _, out, _ = run("--help", COLUMNS=80)
        self.assertNotIn("\u2557", out)
        self.assertIn("install", out)
        _, listed, _ = run("list", COLUMNS=80)
        self.assertNotIn("\u2557", listed)

    def test_home_fits_eighty_columns(self):
        _, out, err = run(COLUMNS=80)
        self.assertEqual(err, "")
        self.assertLessEqual(widest(out), 80)
        for name in ("install", "list", "fonts", "search"):
            self.assertIn(name, out)

    def test_home_fits_forty_columns(self):
        _, out, _ = run(COLUMNS=40)
        self.assertLessEqual(widest(out), 40)


class NoTerminal(unittest.TestCase):
    """الخرج إلى ملف أو أنبوب: نص عادي، بلا رسم."""

    def test_plain_name_when_piped(self):
        _, out, _ = run(COLUMNS=80)
        self.assertTrue(out.startswith("KUiUx\n"))
        self.assertNotIn("\u2588", out)

    def test_version(self):
        code, out, _ = run("--version")
        self.assertEqual(code, 0)
        self.assertIn("kuiux ", out)

    def test_unknown_command(self):
        code, out, err = run("fontz")
        self.assertEqual(code, 2)
        self.assertEqual(out, "")
        self.assertIn("لا يوجد أمر", err)


class Listing(unittest.TestCase):
    def test_the_six_rules_and_the_files(self):
        code, out, _ = run("list")
        self.assertEqual(code, 0)
        self.assertIn("القواعد", out)
        self.assertIn("references/taste.md", out)
        self.assertIn("references/arabic.md", out)
        self.assertIn("examples/settings.html", out)

    def test_fits_forty_columns(self):
        _, out, _ = run("list", COLUMNS=40)
        self.assertLessEqual(widest(out), 40)


class Fonts(unittest.TestCase):
    def test_both_sides_with_arabic_first(self):
        code, out, _ = run("fonts")
        self.assertEqual(code, 0)
        self.assertLess(out.index("العربية"), out.index("اللاتينية"))
        self.assertIn("Alexandria", out)
        self.assertIn("IBM Plex Sans Arabic", out)
        self.assertIn("Inter", out)

    def test_fits_forty_columns(self):
        _, out, _ = run("fonts", COLUMNS=40)
        self.assertLessEqual(widest(out), 40)


class Search(unittest.TestCase):
    def test_finds_a_word_with_the_file_and_the_line(self):
        code, out, _ = run("search", "تباعد")
        self.assertEqual(code, 0)
        first = out.splitlines()[0]
        self.assertRegex(first, r"^[A-Za-z0-9/._-]+\.(md|html):\d+: \S")
        self.assertIn("في", out)

    def test_every_word_must_be_on_the_line(self):
        code, out, _ = run("search", "تباعد", "زوكيني")
        self.assertEqual(code, 1)
        self.assertEqual(out, "")

    def test_says_so_when_nothing_matches(self):
        code, out, err = run("search", "زوكيني")
        self.assertEqual(code, 1)
        self.assertEqual(out, "")
        self.assertIn("لا سطر", err)


class Install(unittest.TestCase):
    def test_copies_the_folder_and_agents(self):
        with tempfile.TemporaryDirectory() as project:
            code, out, _ = run("install", project)
            self.assertEqual(code, 0)
            self.assertTrue(os.path.isfile(os.path.join(project, "AGENTS.md")))
            self.assertTrue(
                os.path.isfile(os.path.join(project, "kuiux-skill", "SKILL.md"))
            )
            self.assertIn("نُسخ إلى " + project, out)

    def test_refuses_to_overwrite(self):
        with tempfile.TemporaryDirectory() as project:
            run("install", project)
            code, out, err = run("install", project)
            self.assertEqual(code, 1)
            self.assertEqual(out, "")
            self.assertIn("موجود من قبل", err)
            self.assertIn("--force", err)

    def test_force_replaces(self):
        with tempfile.TemporaryDirectory() as project:
            run("install", project)
            with open(os.path.join(project, "AGENTS.md"), "w", encoding="utf-8") as handle:
                handle.write("ملفي\n")
            code, _, _ = run("install", project, "--force")
            self.assertEqual(code, 0)
            with open(os.path.join(project, "AGENTS.md"), encoding="utf-8") as handle:
                self.assertNotEqual(handle.read(), "ملفي\n")

    def test_no_such_directory(self):
        code, out, err = run("install", "/no/such/project/here")
        self.assertEqual(code, 2)
        self.assertEqual(out, "")
        self.assertIn("لا يوجد مجلد", err)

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

    def test_arabic_alias(self):
        with tempfile.TemporaryDirectory() as project:
            code, _, _ = run("تثبيت", project)
            self.assertEqual(code, 0)
            self.assertTrue(os.path.isfile(os.path.join(project, "AGENTS.md")))


class Wording(unittest.TestCase):
    def test_no_emoji_no_em_dash_no_exclamation(self):
        for argv in ([], ["list"], ["fonts"], ["search", "تباعد"]):
            _, out, err = run(*argv)
            for text in (out, err):
                self.assertNotIn("\u2014", text)
                self.assertNotIn("!", text)
                self.assertTrue(all(ord(character) < 0x2500 for character in text))


class Readme(unittest.TestCase):
    """ما في الـREADME من رسم، لا بد أن يكون ما يطبعه الأمر نفسه."""

    def setUp(self):
        self.interactive = cli.interactive
        self.columns = os.environ.get("COLUMNS")
        cli.interactive = lambda: True
        os.environ["COLUMNS"] = "80"

    def tearDown(self):
        cli.interactive = self.interactive
        if self.columns is None:
            os.environ.pop("COLUMNS", None)
        else:
            os.environ["COLUMNS"] = self.columns

    def block_after(self, marker):
        text = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
        start = text.index(marker)
        fence = text.index("```", start)
        body_start = text.index("\n", fence) + 1
        body_end = text.index("```", body_start)
        return text[body_start:body_end].rstrip("\n")

    def test_the_readme_shows_what_the_bare_command_prints(self):
        out = io.StringIO()
        with redirect_stdout(out):
            cli.main([])
        printed = out.getvalue().rstrip("\n")
        self.assertEqual(self.block_after("### `kuiux`"), printed)
        self.assertIn(cli.ART[0], printed)

    def test_every_image_in_the_readme_is_in_the_repo(self):
        text = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
        images = re.findall(r'src="([^"]+)"', text)
        self.assertTrue(images, "الـREADME بلا صور")
        for image in images:
            self.assertTrue(os.path.exists(os.path.join(ROOT, image)), image)
            self.assertFalse(image.startswith("/"), image)


if __name__ == "__main__":
    unittest.main()
