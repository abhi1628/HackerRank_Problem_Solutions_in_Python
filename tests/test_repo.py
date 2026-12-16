"""Keep the repo consistent: every solution has a header and is in the README."""

import ast
import re

from helpers import ROOT

SOLUTIONS = sorted(p for p in ROOT.glob("[0-9][0-9]_*/*.py"))
LINK = re.compile(r"https://www\.hackerrank\.com/challenges/[a-z0-9-]+/problem")


def test_solutions_found():
    assert len(SOLUTIONS) == 38


def test_every_solution_has_a_header():
    for path in SOLUTIONS:
        doc = ast.get_docstring(ast.parse(path.read_text(encoding="utf-8")))
        assert doc, f"{path.name} has no docstring"
        assert LINK.search(doc), f"{path.name} has no problem link"
        assert re.search(r"Difficulty: (Easy|Medium|Hard)", doc), path.name


def test_every_solution_is_listed_in_readme():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for path in SOLUTIONS:
        relative = path.relative_to(ROOT).as_posix()
        assert f"({relative})" in readme, f"{relative} missing from README"
