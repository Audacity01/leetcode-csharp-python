"""Keep problems/ and the README in sync: every folder complete, listed and linked."""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
PROBLEM_DIRS = sorted(p for p in (ROOT / "problems").glob("*/*") if p.is_dir())
README = (ROOT / "README.md").read_text(encoding="utf-8")
FOLDER_NAME = re.compile(r"^(?P<number>\d{4})-(?P<slug>[a-z0-9]+(?:-[a-z0-9]+)*)$")
RELATIVE_LINK = re.compile(r"\]\((?!https?://|#)([^)]+)\)")


def test_readme_states_the_problem_count() -> None:
    assert f"{len(PROBLEM_DIRS)} problems" in README


@pytest.mark.parametrize(
    "folder", PROBLEM_DIRS, ids=lambda p: p.relative_to(ROOT / "problems").as_posix()
)
def test_problem_folder_is_complete_and_listed(folder: Path) -> None:
    match = FOLDER_NAME.match(folder.name)
    assert match, f"{folder.name} should be named <nnnn>-<leetcode-slug>"
    for name in ("Solution.cs", "solution.py", "README.md"):
        assert (folder / name).is_file(), f"{folder.name} is missing {name}"

    url = f"https://leetcode.com/problems/{match['slug']}/"
    assert f"[{int(match['number'])}]({url})" in README, "no README row linking the problem"
    assert f"]({folder.relative_to(ROOT).as_posix()}/)" in README, "no README link to the folder"
    assert url in (folder / "README.md").read_text(encoding="utf-8")


@pytest.mark.parametrize(
    "markdown",
    [ROOT / "README.md", *(d / "README.md" for d in PROBLEM_DIRS)],
    ids=lambda p: p.relative_to(ROOT).as_posix(),
)
def test_relative_links_resolve(markdown: Path) -> None:
    text = markdown.read_text(encoding="utf-8")
    missing = [t for t in RELATIVE_LINK.findall(text) if not (markdown.parent / t).exists()]
    assert not missing, f"broken links: {missing}"
