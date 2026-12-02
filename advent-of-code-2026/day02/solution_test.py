from os import path
from solution import solve


def test_solve_example():
    instructions = {"obbvb": 16, "roygbv": 11, "vbgyor": 30, "vvvvvv": 35}
    for program, expected_distance in instructions.items():
        actual = solve(program)
        assert actual == expected_distance


def test_solve():
    actual = solve(_read_file("input"))
    assert actual == 3798


def _read_file(filename: str):
    dir_path = path.dirname(path.realpath(__file__))
    with open(f"{dir_path}/{filename}", "r") as f:
        return f.read().strip()
