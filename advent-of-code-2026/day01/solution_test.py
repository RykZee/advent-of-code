from os import path
from solution import solve, solve_smallest

EXAMPLE = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
""".strip()


def test_solve_example():
    actual = solve(EXAMPLE)
    assert actual == 186276


def test_solve():
    actual = solve(_read_file("input"))
    assert actual == 39288496


def test_solve_smallest_example():
    actual = solve_smallest(EXAMPLE)
    assert actual == 193050


def test_solve_smallest():
    actual = solve_smallest(_read_file("input"))
    assert actual == 102181716


def _read_file(filename: str):
    dir_path = path.dirname(path.realpath(__file__))
    with open(f"{dir_path}/{filename}", "r") as f:
        return f.read().strip()
