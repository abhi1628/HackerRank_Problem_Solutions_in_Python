"""Each solution run on the sample input from its HackerRank problem page."""

import pytest
from helpers import run

SAMPLES = [
    ("01_introduction/python_if_else.py", "3\n", "Weird\n"),
    ("01_introduction/python_if_else.py", "24\n", "Not Weird\n"),
    ("01_introduction/arithmetic_operators.py", "3\n2\n", "5\n1\n6\n"),
    ("01_introduction/python_division.py", "4\n3\n", "1\n1.3333333333333333\n"),
    ("01_introduction/loops.py", "5\n", "0\n1\n4\n9\n16\n"),
    ("01_introduction/write_a_function.py", "1990\n", "False\n"),
    ("01_introduction/print_function.py", "3\n", "123\n"),
    (
        "02_basic_data_types/list_comprehensions.py",
        "1\n1\n1\n2\n",
        "[[0, 0, 0], [0, 0, 1], [0, 1, 0], [1, 0, 0], [1, 1, 1]]\n",
    ),
    ("02_basic_data_types/find_the_runner_up_score.py", "5\n2 3 6 6 5\n", "5\n"),
    (
        "02_basic_data_types/nested_lists.py",
        "5\nHarry\n37.21\nBerry\n37.21\nTina\n37.2\nAkriti\n41\nHarsh\n39\n",
        "Berry\nHarry\n",
    ),
    (
        "02_basic_data_types/finding_the_percentage.py",
        "3\nKrishna 67 68 69\nArjun 70 98 63\nMalika 52 56 60\nMalika\n",
        "56.00\n",
    ),
    (
        "02_basic_data_types/lists.py",
        "12\ninsert 0 5\ninsert 1 10\ninsert 0 6\nprint\nremove 6\nappend 9\n"
        "append 1\nsort\nprint\npop\nreverse\nprint\n",
        "[6, 5, 10]\n[1, 5, 9, 10]\n[9, 5, 1]\n",
    ),
    (
        "03_strings/swap_case.py",
        'HackerRank.com presents "Pythonist 2".\n',
        'hACKERrANK.COM PRESENTS "pYTHONIST 2".\n',
    ),
    ("03_strings/string_split_and_join.py", "this is a string\n", "this-is-a-string\n"),
    (
        "03_strings/whats_your_name.py",
        "Ross\nTaylor\n",
        "Hello Ross Taylor! You just delved into python.\n",
    ),
    ("03_strings/mutations.py", "abracadabra\n5 k\n", "abrackdabra\n"),
    ("03_strings/find_a_string.py", "ABCDCDC\nCDC\n", "2\n"),
    ("03_strings/string_validators.py", "qA2\n", "True\nTrue\nTrue\nTrue\nTrue\n"),
    (
        "03_strings/text_wrap.py",
        "ABCDEFGHIJKLIMNOQRSTUVWXYZ\n4\n",
        "ABCD\nEFGH\nIJKL\nIMNO\nQRST\nUVWX\nYZ\n",
    ),
    (
        "03_strings/designer_door_mat.py",
        "7 21\n",
        "---------.|.---------\n"
        "------.|..|..|.------\n"
        "---.|..|..|..|..|.---\n"
        "-------WELCOME-------\n"
        "---.|..|..|..|..|.---\n"
        "------.|..|..|.------\n"
        "---------.|.---------\n",
    ),
    ("03_strings/capitalize.py", "chris alan\n", "Chris Alan\n"),
    (
        "04_sets/introduction_to_sets.py",
        "10\n161 182 161 154 176 170 167 171 170 174\n",
        "169.375\n",
    ),
    ("04_sets/no_idea.py", "3 2\n1 5 3\n3 1\n5 7\n", "1\n"),
    ("04_sets/symmetric_difference.py", "4\n2 4 5 9\n4\n2 4 11 12\n", "5\n9\n11\n12\n"),
    (
        "04_sets/set_add.py",
        "7\nUK\nChina\nUSA\nFrance\nNew Zealand\nUK\nFrance\n",
        "5\n",
    ),
    (
        "04_sets/set_discard_remove_pop.py",
        "9\n1 2 3 4 5 6 7 8 9\n10\npop\nremove 9\ndiscard 9\ndiscard 8\n"
        "remove 7\npop\ndiscard 6\nremove 5\npop\ndiscard 5\n",
        "4\n",
    ),
    (
        "04_sets/check_strict_superset.py",
        "1 2 3 4 5 6 7 8 9 10 11 12 23 45 84 78\n2\n1 2 3 4 5\n100 11 12\n",
        "False\n",
    ),
    (
        "05_regex_and_parsing/detect_html_tags_attributes_and_values.py",
        "9\n<head>\n<title>HTML</title>\n</head>\n"
        '<object type="application/x-flash" \n'
        '  data="your-file.swf" \n'
        '  width="0" height="0">\n'
        '  <!-- <param name="movie" value="your-file.swf" /> -->\n'
        '  <param name="quality" value="high"/>\n'
        "</object>\n",
        "head\ntitle\nobject\n-> type > application/x-flash\n-> data > your-file.swf\n"
        "-> width > 0\n-> height > 0\nparam\n-> name > quality\n-> value > high\n",
    ),
    (
        "05_regex_and_parsing/html_parser_part_2.py",
        "4\n<!--[if IE 9]>IE9-specific content\n<![endif]-->\n"
        "<div> Welcome to HackerRank</div>\n"
        "<!--[if IE 9]>IE9-specific content<![endif]-->\n",
        ">>> Multi-line Comment\n[if IE 9]>IE9-specific content\n<![endif]\n"
        ">>> Data\n Welcome to HackerRank\n"
        ">>> Single-line Comment\n[if IE 9]>IE9-specific content<![endif]\n",
    ),
]


@pytest.mark.parametrize(
    ("path", "stdin", "expected"), SAMPLES, ids=[s[0].split("/")[-1] for s in SAMPLES]
)
def test_sample(path, stdin, expected):
    assert run(path, stdin) == expected


def test_string_formatting_first_and_last_rows():
    lines = run("03_strings/string_formatting.py", "17\n").splitlines()
    assert len(lines) == 17
    assert lines[0] == "    1     1     1     1"
    assert lines[-1] == "   17    21    11 10001"


def test_text_alignment_shape():
    lines = run("03_strings/text_alignment.py", "5\n").splitlines()
    assert len(lines) == 5 + 6 + 3 + 6 + 5
    assert lines[0] == "    H    "
    assert lines[-1].strip() == "H"
    assert set("".join(lines)) <= {"H", " "}


def test_tuples_prints_hash_of_tuple():
    assert run("02_basic_data_types/tuples.py", "2\n1 2\n") == f"{hash((1, 2))}\n"
