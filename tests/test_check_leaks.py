"""Run the pre-release checker against isolated Git fixtures."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


CHECKER = Path(__file__).resolve().parents[1] / "scripts/check-leaks.py"


class LeakCheckTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.git("init", "-q")
        (self.root / "bundle-sources.json").write_text("{}", encoding="utf-8")
        (self.root / "clean.md").write_text("A portable project path: docs/start.md\n", encoding="utf-8")
        self.git("add", "bundle-sources.json", "clean.md")

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.root, check=True, capture_output=True)

    def check(self, *args):
        return subprocess.run([sys.executable, str(CHECKER), *args], cwd=self.root, capture_output=True, text=True)

    def test_reports_tracked_home_path_and_tokens_then_accepts_clean_tree(self):
        token_file = self.root / "private-tokens.txt"
        token_file.write_text("# private patterns\nfixture.token\nregex:fixture-[0-9]+\n", encoding="utf-8")
        home = "/" + "/".join(("Users", "fixture-user", "project"))
        planted = self.root / "planted.md"
        planted.write_text(f"{home}\nfixture.token\nfixture-42\nfixtureXtoken\n", encoding="utf-8")
        self.git("add", "planted.md")

        result = self.check("--tokens", str(token_file))
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(result.stdout.splitlines(), [
            "planted.md:1: absolute-home-path",
            "planted.md:2: personal-token (line 2)",
            "planted.md:3: personal-token (line 3)",
        ])

        self.git("rm", "--cached", "-q", "planted.md")
        result = self.check("--tokens", str(token_file))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "")

    def test_missing_tokens_does_not_disable_generic_checks(self):
        private = ".".join(("172", "16", "5", "9"))
        public = ".".join(("172", "32", "5", "9"))
        (self.root / "network.md").write_text(f"{private}\n{public}\n", encoding="utf-8")
        self.git("add", "network.md")

        result = self.check()
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(result.stdout.splitlines(), [
            "No personal token file; running generic leak checks only.",
            "network.md:1: private-ipv4",
        ])
