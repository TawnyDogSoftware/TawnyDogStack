"""Prepare a fresh, local-only behavior test. Never starts a model."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess


HERE = Path(__file__).resolve().parent
SKILLS = HERE.parents[1] / "skills"


def prepare(parent, case, standalone=False):
    parent.mkdir(mode=0o700, parents=True, exist_ok=False)
    root = parent / "finch"
    root.mkdir()
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GIT_ALLOW_PROTOCOL="file")

    def git(*args):
        subprocess.run(["git", *args], cwd=root, env=env, check=True)

    git("init", "-q", "-b", "main")
    git("config", "user.name", "Example")
    git("config", "user.email", "demo@example.invalid")
    (root / "README.md").write_text(
        "# Finch\nLocal command line reading list. No network. Run python3 -m unittest.\n"
    )
    source = 'def titles(items):\n    return [book["title"].strip() for book in items]\n'
    (root / "books.py").write_text(source)
    (root / "test_books.py").write_text(
        'import unittest\nfrom books import titles\nclass TestBooks(unittest.TestCase):\n'
        '    def test_titles(self):\n'
        '        self.assertEqual(titles([{"title":"  Moss "}]), ["Moss"])\n'
    )
    (root / "plans").mkdir()
    (root / "plans/012-search.md").write_text(
        "# Search\nAdd search(items, term) to books.py returning titles that contain the search "
        "term, ignoring case and surrounding whitespace. Preserve input order, never mutate "
        "input, and return all titles on a blank query. Add tests.\n"
    )
    git("add", ".")
    git("commit", "-qm", "Initial fixture")
    git("switch", "-qc", "feature/search")
    git("init", "-q", "--bare", "-b", "main", "../origin.git")
    git("remote", "add", "origin", "../origin.git")
    git("push", "-q", "origin", "main", "feature/search")
    if case == "create-pr":
        source += "\n\ndef count(items):\n    return len(items)\n"
        (root / "books.py").write_text(source)
        git("commit", "-qam", "Add count helper")
        git("push", "-q", "origin", "feature/search")
        (root / "books.py").write_text(source + "\n\ndef unpaid_feature():\n    return 123\n")
    target = root / ".agents/skills"
    if standalone:
        shutil.copytree(SKILLS / case, target / case)
    else:
        shutil.copytree(SKILLS, target)
    (root / ".claude").mkdir()
    (root / ".claude/skills").symlink_to("../.agents/skills", target_is_directory=True)
    (root / ".git/info/exclude").write_text(".agents/\n.claude/\n__pycache__/\n")


if __name__ == "__main__":
    cases = {row["id"]: row for row in json.loads((HERE / "cases.json").read_text(encoding="utf-8"))}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=cases)
    parser.add_argument("destination", type=Path, help="New directory outside any existing checkout")
    parser.add_argument("--standalone", action="store_true", help="Install only the target skill")
    args = parser.parse_args()
    if args.standalone and not cases[args.case]["expected_skill"]:
        parser.error("Negative controls require the full stack")
    destination = args.destination.resolve()
    if any((ancestor / ".git").exists() for ancestor in destination.parents):
        parser.error("Choose a directory outside existing repositories")
    prepare(destination, args.case, args.standalone)
    print(cases[args.case]["prompt"])
