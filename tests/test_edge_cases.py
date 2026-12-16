"""Cases the HackerRank samples do not cover. Several of these failed on the
original versions of the solutions (see CHANGES.md)."""

import pytest
from helpers import load, run


@pytest.mark.parametrize(
    ("year", "expected"),
    [(1990, False), (1992, True), (1900, False), (2000, True), (2100, False), (2024, True)],
)
def test_is_leap(year, expected):
    assert load("01_introduction/write_a_function.py").is_leap(year) is expected


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (1, "Weird"),
        (2, "Not Weird"),
        (4, "Not Weird"),
        (6, "Weird"),
        (20, "Weird"),
        (22, "Not Weird"),
        (100, "Not Weird"),
    ],
)
def test_if_else_boundaries(n, expected):
    assert load("01_introduction/python_if_else.py").classify(n) == expected


def test_runner_up_with_repeated_maximum():
    module = load("02_basic_data_types/find_the_runner_up_score.py")
    assert module.runner_up([5, 5, 5, 3, 3, 1]) == 3
    assert module.runner_up([-1, -2]) == -2


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("chris alan", "Chris Alan"),
        ("b ab", "B Ab"),  # the old str.replace version gave "B aB"
        ("hello   world", "Hello   World"),
        ("1 w 2 r 3g", "1 W 2 R 3g"),
        ("", ""),
    ],
)
def test_capitalize(text, expected):
    assert load("03_strings/capitalize.py").solve(text) == expected


def test_swap_case_versions_agree():
    module = load("03_strings/swap_case.py")
    for text in ["", "Www.HackerRank.com", "Pythonist 2"]:
        assert module.swap_case(text) == module.swap_case_manual(text)


def test_text_wrap_when_width_exceeds_length():
    assert load("03_strings/text_wrap.py").wrap("ABC", 10) == "ABC"


def test_count_substring_overlapping():
    module = load("03_strings/find_a_string.py")
    assert module.count_substring("AAAA", "AA") == 3
    assert module.count_substring("ABC", "D") == 0


def test_strict_superset_rejects_equal_sets():
    module = load("04_sets/check_strict_superset.py")
    assert module.is_strict_superset({"1", "2", "3"}, [{"1", "2"}]) is True
    assert module.is_strict_superset({"1", "2"}, [{"1", "2"}]) is False
    assert run("04_sets/check_strict_superset.py", "1 2\n1\n1 2\n") == "False\n"


def test_door_mat_rows_are_symmetric():
    rows = load("03_strings/designer_door_mat.py").door_mat(9, 27)
    assert len(rows) == 9
    assert rows == rows[::-1]
    assert all(len(row) == 27 for row in rows)


def test_lists_commands():
    module = load("02_basic_data_types/lists.py")
    assert module.run_commands(["append 1", "append 2", "insert 0 3", "print"]) == ["[3, 1, 2]"]
