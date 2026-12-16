# HackerRank Problem Solutions in Python

[![tests](https://github.com/abhi1628/HackerRank_Problem_Solutions_in_Python/actions/workflows/tests.yml/badge.svg)](https://github.com/abhi1628/HackerRank_Problem_Solutions_in_Python/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Solutions](https://img.shields.io/badge/solutions-38-informational)

My solutions to problems from the [HackerRank Python track](https://www.hackerrank.com/domains/python),
grouped the same way HackerRank groups them. Each file is a complete program:
it reads the problem's input from stdin and prints the expected output, so it
can be pasted into the HackerRank editor or run locally.

Every solution starts with a short header giving the problem name, link,
difficulty and the idea behind the approach. All of them are checked against
the sample input from the problem page, plus extra edge cases, by the test
suite in [`tests/`](tests/).

## Contents

- [Repository layout](#repository-layout)
- [Running a solution](#running-a-solution)
- [Running the tests](#running-the-tests)
- [Problem index](#problem-index)
- [Notes on HackerRank quirks](#notes-on-hackerrank-quirks)
- [Adding a new solution](#adding-a-new-solution)

## Repository layout

```
01_introduction/          6 solutions
02_basic_data_types/      6 solutions
03_strings/              11 solutions
04_sets/                  6 solutions
05_regex_and_parsing/     2 solutions
06_numpy/                 7 solutions
tests/                   pytest suite (samples, edge cases, repo checks)
CHANGES.md               old file name -> new file name, and bugs fixed
requirements.txt         numpy, pytest
```

38 solutions in total: 36 Easy, 2 Medium.

## Running a solution

Each file reads from standard input, the same way HackerRank feeds it.
Type the input and press Ctrl+D (Ctrl+Z then Enter on Windows), or pipe it in:

```console
$ echo "chris alan" | python 03_strings/capitalize.py
Chris Alan

$ printf "7 21\n" | python 03_strings/designer_door_mat.py
---------.|.---------
------.|..|..|.------
---.|..|..|..|..|.---
-------WELCOME-------
---.|..|..|..|..|.---
------.|..|..|.------
---------.|.---------
```

Only the NumPy solutions need a third-party package (`pip install numpy`).

## Running the tests

```console
$ pip install -r requirements.txt
$ python -m pytest
...................................................................   [100%]
67 passed
```

The suite has three parts:

| File | What it checks |
|---|---|
| `tests/test_samples.py` | Each solution, run as a script on the sample input from its problem page. |
| `tests/test_numpy.py` | The NumPy solutions. Values are compared rather than spacing, because NumPy's print layout changes between versions. |
| `tests/test_edge_cases.py` | Inputs the samples miss, such as century leap years, a repeated maximum score, equal sets for "strict" superset, and runs of spaces in Capitalize!. |
| `tests/test_repo.py` | Every solution has a header with a problem link and difficulty, and is listed in this README. |

The same tests run on GitHub Actions for Python 3.10 to 3.13 on every push,
along with a [Ruff](https://docs.astral.sh/ruff/) lint and format check.

## Problem index

### Introduction (6)

| # | Problem | Difficulty | Solution | Key idea |
|---|---|---|---|---|
| 1 | [Arithmetic Operators](https://www.hackerrank.com/challenges/python-arithmetic-operators/problem) | Easy | [arithmetic_operators.py](01_introduction/arithmetic_operators.py) | `+`, `-`, `*` |
| 2 | [Loops](https://www.hackerrank.com/challenges/python-loops/problem) | Easy | [loops.py](01_introduction/loops.py) | `for` with `range` |
| 3 | [Print Function](https://www.hackerrank.com/challenges/python-print/problem) | Easy | [print_function.py](01_introduction/print_function.py) | `print(*range(...), sep="")` |
| 4 | [Python: Division](https://www.hackerrank.com/challenges/python-division/problem) | Easy | [python_division.py](01_introduction/python_division.py) | `//` vs `/` |
| 5 | [Python If-Else](https://www.hackerrank.com/challenges/py-if-else/problem) | Easy | [python_if_else.py](01_introduction/python_if_else.py) | Conditionals and chained comparisons |
| 6 | [Write a function](https://www.hackerrank.com/challenges/write-a-function/problem) | Medium | [write_a_function.py](01_introduction/write_a_function.py) | Leap-year rule in one boolean expression |

### Basic Data Types (6)

| # | Problem | Difficulty | Solution | Key idea |
|---|---|---|---|---|
| 1 | [Find the Runner-Up Score!](https://www.hackerrank.com/challenges/find-second-maximum-number-in-a-list/problem) | Easy | [find_the_runner_up_score.py](02_basic_data_types/find_the_runner_up_score.py) | `sorted(set(...))[-2]` |
| 2 | [Finding the percentage](https://www.hackerrank.com/challenges/finding-the-percentage/problem) | Easy | [finding_the_percentage.py](02_basic_data_types/finding_the_percentage.py) | Dict of lists, f-string formatting |
| 3 | [List Comprehensions](https://www.hackerrank.com/challenges/list-comprehensions/problem) | Easy | [list_comprehensions.py](02_basic_data_types/list_comprehensions.py) | Nested comprehension with a filter |
| 4 | [Lists](https://www.hackerrank.com/challenges/python-lists/problem) | Easy | [lists.py](02_basic_data_types/lists.py) | Dispatch commands with `getattr` |
| 5 | [Nested Lists](https://www.hackerrank.com/challenges/nested-list/problem) | Easy | [nested_lists.py](02_basic_data_types/nested_lists.py) | Second lowest distinct value, then filter |
| 6 | [Tuples](https://www.hackerrank.com/challenges/python-tuples/problem) | Easy | [tuples.py](02_basic_data_types/tuples.py) | `hash()` of a tuple (submit as PyPy 3) |

### Strings (11)

| # | Problem | Difficulty | Solution | Key idea |
|---|---|---|---|---|
| 1 | [Capitalize!](https://www.hackerrank.com/challenges/capitalize/problem) | Easy | [capitalize.py](03_strings/capitalize.py) | Split on one space to keep spacing |
| 2 | [Designer Door Mat](https://www.hackerrank.com/challenges/designer-door-mat/problem) | Easy | [designer_door_mat.py](03_strings/designer_door_mat.py) | `str.center` with a fill character |
| 3 | [Find a string](https://www.hackerrank.com/challenges/find-a-string/problem) | Easy | [find_a_string.py](03_strings/find_a_string.py) | Sliding window, overlapping matches |
| 4 | [Mutations](https://www.hackerrank.com/challenges/python-mutations/problem) | Easy | [mutations.py](03_strings/mutations.py) | Rebuild an immutable string from slices |
| 5 | [String Formatting](https://www.hackerrank.com/challenges/python-string-formatting/problem) | Easy | [string_formatting.py](03_strings/string_formatting.py) | Format specs `d`, `o`, `X`, `b` with a width |
| 6 | [String Split and Join](https://www.hackerrank.com/challenges/python-string-split-and-join/problem) | Easy | [string_split_and_join.py](03_strings/string_split_and_join.py) | `split` / `join` |
| 7 | [String Validators](https://www.hackerrank.com/challenges/string-validators/problem) | Easy | [string_validators.py](03_strings/string_validators.py) | `any()` over string methods |
| 8 | [sWAP cASE](https://www.hackerrank.com/challenges/swap-case/problem) | Easy | [swap_case.py](03_strings/swap_case.py) | `str.swapcase()` |
| 9 | [Text Alignment](https://www.hackerrank.com/challenges/text-alignment/problem) | Easy | [text_alignment.py](03_strings/text_alignment.py) | `rjust`, `ljust`, `center` |
| 10 | [Text Wrap](https://www.hackerrank.com/challenges/text-wrap/problem) | Easy | [text_wrap.py](03_strings/text_wrap.py) | `textwrap.fill` |
| 11 | [What's Your Name?](https://www.hackerrank.com/challenges/whats-your-name/problem) | Easy | [whats_your_name.py](03_strings/whats_your_name.py) | f-strings |

### Sets (6)

| # | Problem | Difficulty | Solution | Key idea |
|---|---|---|---|---|
| 1 | [Check Strict Superset](https://www.hackerrank.com/challenges/py-check-strict-superset/problem) | Easy | [check_strict_superset.py](04_sets/check_strict_superset.py) | `a > b` (proper superset) |
| 2 | [Introduction to Sets](https://www.hackerrank.com/challenges/py-introduction-to-sets/problem) | Easy | [introduction_to_sets.py](04_sets/introduction_to_sets.py) | Average of distinct values |
| 3 | [No Idea!](https://www.hackerrank.com/challenges/no-idea/problem) | Medium | [no_idea.py](04_sets/no_idea.py) | O(1) set membership, boolean arithmetic |
| 4 | [Set .add()](https://www.hackerrank.com/challenges/py-set-add/problem) | Easy | [set_add.py](04_sets/set_add.py) | `set.add` |
| 5 | [Set .discard(), .remove() & .pop()](https://www.hackerrank.com/challenges/py-set-discard-remove-pop/problem) | Easy | [set_discard_remove_pop.py](04_sets/set_discard_remove_pop.py) | `discard` vs `remove` vs `pop` |
| 6 | [Symmetric Difference](https://www.hackerrank.com/challenges/symmetric-difference/problem) | Easy | [symmetric_difference.py](04_sets/symmetric_difference.py) | `a ^ b` |

### Regex and Parsing (2)

| # | Problem | Difficulty | Solution | Key idea |
|---|---|---|---|---|
| 1 | [Detect HTML Tags, Attributes and Attribute Values](https://www.hackerrank.com/challenges/detect-html-tags-attributes-and-attribute-values/problem) | Easy | [detect_html_tags_attributes_and_values.py](05_regex_and_parsing/detect_html_tags_attributes_and_values.py) | `html.parser.HTMLParser` |
| 2 | [HTML Parser - Part 2](https://www.hackerrank.com/challenges/html-parser-part-2/problem) | Easy | [html_parser_part_2.py](05_regex_and_parsing/html_parser_part_2.py) | `handle_comment`, `handle_data` |

### NumPy (7)

| # | Problem | Difficulty | Solution | Key idea |
|---|---|---|---|---|
| 1 | [Array Mathematics](https://www.hackerrank.com/challenges/np-array-mathematics/problem) | Easy | [array_mathematics.py](06_numpy/array_mathematics.py) | Element-wise operators |
| 2 | [Dot and Cross](https://www.hackerrank.com/challenges/np-dot-and-cross/problem) | Easy | [dot_and_cross.py](06_numpy/dot_and_cross.py) | `np.dot` matrix product |
| 3 | [Eye and Identity](https://www.hackerrank.com/challenges/np-eye-and-identity/problem) | Easy | [eye_and_identity.py](06_numpy/eye_and_identity.py) | `np.eye` |
| 4 | [Floor, Ceil and Rint](https://www.hackerrank.com/challenges/floor-ceil-and-rint/problem) | Easy | [floor_ceil_and_rint.py](06_numpy/floor_ceil_and_rint.py) | `floor`, `ceil`, `rint` |
| 5 | [Mean, Var, and Std](https://www.hackerrank.com/challenges/np-mean-var-and-std/problem) | Easy | [mean_var_and_std.py](06_numpy/mean_var_and_std.py) | `mean`, `var`, `std` with `axis` |
| 6 | [Min and Max](https://www.hackerrank.com/challenges/np-min-and-max/problem) | Easy | [min_and_max.py](06_numpy/min_and_max.py) | `min` along axis 1, then `max` |
| 7 | [Sum and Prod](https://www.hackerrank.com/challenges/np-sum-and-prod/problem) | Easy | [sum_and_prod.py](06_numpy/sum_and_prod.py) | `sum` along an axis, then `prod` |

## Notes on HackerRank quirks

- **Tuples.** The expected output is the hash of a tuple, and the sample was
  produced by Python 2 / PyPy. Submit this one with the **PyPy 3** language
  option. CPython 3 prints a different number, which is not wrong, just not
  what the checker wants.
- **NumPy output format.** HackerRank runs an older NumPy, whose arrays print
  with an extra space for the sign (`[ 1.  2.]`). `np.set_printoptions(sign=" ")`
  reproduces that where the checker needs it. Locally, a newer NumPy may print
  slightly different spacing, which is why `tests/test_numpy.py` compares the
  numbers only.
- **Function-only problems.** For problems where HackerRank asks you to write
  just a function (for example `is_leap`, `solve`, `wrap`), the file also holds
  a short `if __name__ == "__main__":` block that does what HackerRank's hidden
  stub does. Paste only the function into the editor if the stub is locked.

## Adding a new solution

1. Put the file in the folder for its HackerRank subdomain, named in
   `snake_case.py` after the problem title.
2. Start it with a docstring in this form:

   ```python
   """Problem Title
   https://www.hackerrank.com/challenges/<slug>/problem
   Subdomain: Strings | Difficulty: Easy

   One or two sentences on the approach.
   """
   ```

3. Add the sample input and output to `tests/test_samples.py`.
4. Add a row to the problem index above. `tests/test_repo.py` fails until
   steps 2 and 4 are done.
