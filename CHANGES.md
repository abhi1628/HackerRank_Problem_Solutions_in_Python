# Changes

## 2026-12 restructure

The original repo had 38 solution files at the top level with no `.py`
extension, so GitHub showed them as plain text and they could not be run or
imported directly. They are now `.py` files in folders that follow
HackerRank's subdomains, and each one starts with a docstring holding the
problem link, difficulty and approach.

### Bugs fixed

| Solution | Problem in the old version | Fix |
|---|---|---|
| Write a function | Used `year` instead of the parameter `y`, so `is_leap` raised `NameError` for any year divisible by 4. It only passed on HackerRank because the stub happens to define a global `year`. Also returned `False` for years outside 1900..10^5 instead of applying the rule. | One expression: `year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)`. |
| Check Strict Superset | Used `issuperset`, which is True for equal sets, so a "strict" superset check passed when A equalled B. | `a > other` (proper superset). |
| Capitalize! | `str.replace` on the whole string also changed matches inside other words: `"b ab"` became `"B aB"`. | Capitalize each word from `s.split(" ")`, which also keeps runs of spaces. |
| Text Wrap | Missing `import textwrap`; `result` was never set when `max_width >= len(string)`, raising `UnboundLocalError`. | `textwrap.fill(string, max_width)`. |
| sWAP cASE | `new_s` was never set for an empty string, raising `UnboundLocalError`. | `s.swapcase()` (a manual version is kept for comparison). |
| What's Your Name? | `(len(a) and len(b)) <= 10` only checked the last name and printed nothing when it was longer than 10 characters. | Removed the check; the constraint is guaranteed by the problem. |
| Arithmetic Operators | `(a and b) >= 1` is not a range check on both numbers and silently printed nothing for `a = 0`. | Removed the check. |
| Detect HTML Tags, Attributes and Attribute Values | Hand-written regex missed single-quoted values and attributes with no value, and depended on input lines ending in a space. | Uses `html.parser.HTMLParser`, which handles tags across lines and skips comments. |
| Find the Runner-Up Score! | Correct, but removed the maximum in an O(n^2) loop. | `sorted(set(scores))[-2]`. |

Other clean-ups: unused imports removed from Python If-Else, the
`dict` built-in is no longer shadowed in Finding the percentage, tracking
query strings (`?h_r=next-challenge...`) removed from links, and function-only
solutions gained a `__main__` block so every file runs on its own.

### Added

- `README.md` with a problem index, run instructions and notes.
- `tests/` (67 pytest tests), `requirements.txt`, `pyproject.toml`.
- `.github/workflows/tests.yml`: tests on Python 3.10 to 3.13 and a Ruff lint job.

### Old name -> new name

| Old file | New file |
|---|---|
| `Arithmetic Operators` | [`01_introduction/arithmetic_operators.py`](01_introduction/arithmetic_operators.py) |
| `Array Mathematics` | [`06_numpy/array_mathematics.py`](06_numpy/array_mathematics.py) |
| `Capitalize` | [`03_strings/capitalize.py`](03_strings/capitalize.py) |
| `Check Strict Superset` | [`04_sets/check_strict_superset.py`](04_sets/check_strict_superset.py) |
| `Designer Door Mat` | [`03_strings/designer_door_mat.py`](03_strings/designer_door_mat.py) |
| `Detect HTML Tags, Attributes and Attribute Values` | [`05_regex_and_parsing/detect_html_tags_attributes_and_values.py`](05_regex_and_parsing/detect_html_tags_attributes_and_values.py) |
| `Dot and Cross` | [`06_numpy/dot_and_cross.py`](06_numpy/dot_and_cross.py) |
| `Eye and Identity` | [`06_numpy/eye_and_identity.py`](06_numpy/eye_and_identity.py) |
| `Find a String` | [`03_strings/find_a_string.py`](03_strings/find_a_string.py) |
| `Find the Runner-Up Score` | [`02_basic_data_types/find_the_runner_up_score.py`](02_basic_data_types/find_the_runner_up_score.py) |
| `Finding the Percentage` | [`02_basic_data_types/finding_the_percentage.py`](02_basic_data_types/finding_the_percentage.py) |
| `Floor, Ceil and Rint` | [`06_numpy/floor_ceil_and_rint.py`](06_numpy/floor_ceil_and_rint.py) |
| `HTML Parser- Part 2` | [`05_regex_and_parsing/html_parser_part_2.py`](05_regex_and_parsing/html_parser_part_2.py) |
| `Introduction to Sets` | [`04_sets/introduction_to_sets.py`](04_sets/introduction_to_sets.py) |
| `List Comprehensions` | [`02_basic_data_types/list_comprehensions.py`](02_basic_data_types/list_comprehensions.py) |
| `Lists` | [`02_basic_data_types/lists.py`](02_basic_data_types/lists.py) |
| `Loops` | [`01_introduction/loops.py`](01_introduction/loops.py) |
| `Mean, Var and STD` | [`06_numpy/mean_var_and_std.py`](06_numpy/mean_var_and_std.py) |
| `Min and Max` | [`06_numpy/min_and_max.py`](06_numpy/min_and_max.py) |
| `Mutations` | [`03_strings/mutations.py`](03_strings/mutations.py) |
| `Nested Lists` | [`02_basic_data_types/nested_lists.py`](02_basic_data_types/nested_lists.py) |
| `Print Function` | [`01_introduction/print_function.py`](01_introduction/print_function.py) |
| `Python Division` | [`01_introduction/python_division.py`](01_introduction/python_division.py) |
| `Python If Else` | [`01_introduction/python_if_else.py`](01_introduction/python_if_else.py) |
| `Set .discard(), .remove() & .pop()` | [`04_sets/set_discard_remove_pop.py`](04_sets/set_discard_remove_pop.py) |
| `String Formatting` | [`03_strings/string_formatting.py`](03_strings/string_formatting.py) |
| `String Split and Join` | [`03_strings/string_split_and_join.py`](03_strings/string_split_and_join.py) |
| `String Validators` | [`03_strings/string_validators.py`](03_strings/string_validators.py) |
| `Sum and Prod` | [`06_numpy/sum_and_prod.py`](06_numpy/sum_and_prod.py) |
| `Symmetric Difference` | [`04_sets/symmetric_difference.py`](04_sets/symmetric_difference.py) |
| `Text Alignment` | [`03_strings/text_alignment.py`](03_strings/text_alignment.py) |
| `Text Wrap` | [`03_strings/text_wrap.py`](03_strings/text_wrap.py) |
| `Tuples` | [`02_basic_data_types/tuples.py`](02_basic_data_types/tuples.py) |
| `What's Your Name` | [`03_strings/whats_your_name.py`](03_strings/whats_your_name.py) |
| `Write a Function` | [`01_introduction/write_a_function.py`](01_introduction/write_a_function.py) |
| `no_idea` | [`04_sets/no_idea.py`](04_sets/no_idea.py) |
| `sWAP cASE` | [`03_strings/swap_case.py`](03_strings/swap_case.py) |
| `set.add ()` | [`04_sets/set_add.py`](04_sets/set_add.py) |
