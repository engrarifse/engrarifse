import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
import update_profile as u  # noqa: E402

REPOS = {
    "old": {"README.md": "# Old one\n\nTests a | thing. More.\n", "requirements.txt": "pytest>=8\ntorch\n"},
    "two": {"README.md": "# Two\n\nSecond.\n\n![Chart](docs/a.png)\n", "docs/a.png": "picture two", ".github/workflows/tests.yml": ""},
    "new": {"README.md": "# New\n\n![Chart <b>](docs/a.png)\n\nThe newest.\n", "docs/a.png": "picture new", "requirements-dev.txt": "-r requirements.txt\npytest\n"},
    "me": {"README.md": "# Profile\n"}, "secret": {"README.md": "# Hidden\n"}, "copy": {"README.md": "# Fork\n"},
}


def github(url):
    if "/users/" in url:
        return json.dumps([{"name": n, "fork": n == "copy", "archived": False, "private": False, "size": 1, "default_branch": "main", "description": None, "created_at": f"2026-01-0{i + 1}"} for i, n in enumerate(REPOS)]).encode()
    parts = url.split("/")
    if "/git/trees/" in url:
        return json.dumps({"tree": [{"path": p, "type": "blob"} for p in REPOS[parts[5]]]}).encode()
    return REPOS[parts[4]][url.split("/main/")[1]].encode()


class Profile(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.root = Path(self.folder.name)
        (self.root / "profile.toml").write_text('user = "me"\nai = ["old"]\nmachines = ["two"]\nthesis = []\nsince = 2026-01-02\nhide = ["secret"]\nlinkedin = ""\nemail = ""\n', encoding="utf-8")
        (self.root / "template.md").write_text("{{count}}\n{{ai}}\n=====\n{{machines}}\n{{tools}}\n{{contact}}", encoding="utf-8")

    def tearDown(self):
        self.folder.cleanup()

    def text(self):
        return (self.root / "README.md").read_text(encoding="utf-8")

    def test_projects_come_by_themselves(self):
        self.assertEqual(u.main(self.root, github), 0)
        text = self.text()
        self.assertIn("3 projects", text)
        self.assertLess(text.index("The newest."), text.index("Second."))
        self.assertLess(text.index("Tests a"), text.index("====="))
        for name in ("Hidden", "Fork", "Profile", "<b>"):
            self.assertNotIn(name, text)
        self.assertIn("Tests a &#124; thing.", text)
        self.assertIn('alt="pytest: 2"', text)

    def test_new_ai_project_goes_to_the_top(self):
        settings = {"ai": ["a"], "machines": ["m"], "thesis": ["t"]}
        projects = [{"name": n, "title": t, "text": "", "tools": tools} for n, t, tools in (("m", "M", set()), ("a", "A", set()), ("x", "AI helper", set()), ("y", "Bench", set()), ("z", "Net", {"PyTorch"}), ("t", "Thesis", set()))]
        first, second, thesis = u.sort(projects, settings)
        self.assertEqual(([p["name"] for p in first], [p["name"] for p in second]), (["x", "z", "a"], ["y", "m"]))
        self.assertEqual([p["name"] for p in thesis], ["t"])

    def test_old_repository_is_only_there_if_it_is_in_a_list(self):
        file = self.root / "profile.toml"
        file.write_text(file.read_text().replace('ai = ["old"]', "ai = []"))
        u.main(self.root, github)
        self.assertNotIn("Old one", self.text())
        self.assertIn("2 projects", self.text())

    def test_project_right_after_the_first_push(self):
        """GitHub still says size 0 then. A repository without a commit is left out."""
        def get(url):
            if "/users/" in url:
                return github(url).replace(b'"size": 1', b'"size": 0')
            if "/me/new/git/" in url:
                raise u.EmptyRepository(url)
            return github(url)
        u.main(self.root, get)
        self.assertIn("2 projects", self.text())

    def test_tools_are_found_by_file_name(self):
        self.assertEqual(u.tools_of(["matlab/a.m", "Dockerfile", "b.md"], set()), {"MATLAB", "Docker"})

    def test_each_card_has_its_own_picture(self):
        u.main(self.root, github)
        self.assertEqual((self.root / "pictures/project-new.png").read_text(), "picture new")
        self.assertEqual((self.root / "pictures/project-two.png").read_text(), "picture two")

    def test_no_answer_keeps_the_old_page(self):
        u.main(self.root, github)
        before = self.text()

        def broken(url):
            raise u.NoAnswer("offline")
        self.assertEqual(u.main(self.root, broken), 1)
        self.assertEqual(self.text(), before)

    def test_no_repository_keeps_the_old_page(self):
        self.assertEqual(u.main(self.root, lambda url: b"[]"), 1)
        self.assertFalse((self.root / "README.md").exists())

    def test_text_is_cut_after_a_sentence(self):
        self.assertEqual(u.shorten("One two. " + "x" * 300), "One two.")
        self.assertLessEqual(len(u.shorten("word " * 100)), 265)


if __name__ == "__main__":
    unittest.main()
