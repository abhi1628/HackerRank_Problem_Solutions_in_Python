"""NumPy solutions. Values are compared, not spacing: NumPy's print layout
changes between versions, and HackerRank runs an older one."""

import pytest
from helpers import numbers, run

pytest.importorskip("numpy")

CASES = [
    (
        "06_numpy/array_mathematics.py",
        "1 4\n1 2 3 4\n5 6 7 8\n",
        [6, 8, 10, 12, -4, -4, -4, -4, 5, 12, 21, 32, 0, 0, 0, 0, 1, 2, 3, 4, 1, 64, 2187, 65536],
    ),
    (
        "06_numpy/floor_ceil_and_rint.py",
        "1.1 2.2 3.3 4.4 5.5 6.6 7.7 8.8 9.9\n",
        [1, 2, 3, 4, 5, 6, 7, 8, 9, 2, 3, 4, 5, 6, 7, 8, 9, 10, 1, 2, 3, 4, 6, 7, 8, 9, 10],
    ),
    ("06_numpy/sum_and_prod.py", "2 2\n1 2\n3 4\n", [24]),
    ("06_numpy/min_and_max.py", "4 2\n2 5\n3 7\n1 3\n4 0\n", [3]),
    ("06_numpy/mean_var_and_std.py", "2 2\n1 2\n3 4\n", [1.5, 3.5, 1, 1, 1.11803398875]),
    ("06_numpy/dot_and_cross.py", "2\n1 2\n3 4\n1 2\n3 4\n", [7, 10, 15, 22]),
    ("06_numpy/eye_and_identity.py", "3 3\n", [1, 0, 0, 0, 1, 0, 0, 0, 1]),
]


@pytest.mark.parametrize(
    ("path", "stdin", "expected"), CASES, ids=[c[0].split("/")[-1] for c in CASES]
)
def test_numpy_sample(path, stdin, expected):
    assert numbers(run(path, stdin)) == pytest.approx(expected)
