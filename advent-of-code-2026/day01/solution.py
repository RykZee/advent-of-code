def solve(text: str):
    numbers_map = _get_numbers_map(text)
    largest_numbers = _largest_three(numbers_map)
    return largest_numbers[0] * largest_numbers[1] * largest_numbers[2]


def solve_smallest(text: str):
    numbers_map = _get_numbers_map(text)
    smallest_numbers = _smallest_three(numbers_map)
    return smallest_numbers[0] * smallest_numbers[1] * smallest_numbers[2]


def _largest_three(numbers_map: dict[str, int]) -> list[int]:
    largest_numbers = []
    for _ in range(3):
        largest_number = _find_largest_number(numbers_map)
        largest_numbers.append(int(largest_number))
        numbers_map.pop(largest_number)
    return largest_numbers


def _smallest_three(numbers_map: dict[str, int]) -> list[int]:
    smallest_numbers = []
    for _ in range(3):
        smallest_number = _find_smallest_number(numbers_map)
        smallest_numbers.append(int(smallest_number))
        numbers_map.pop(smallest_number)
    return smallest_numbers


def _find_largest_number(numbers_map):
    largest_number = ""
    nr_of_occurrances = -1

    for number, occurrances in numbers_map.items():
        if occurrances > nr_of_occurrances:
            nr_of_occurrances = occurrances
            largest_number = number

    return largest_number


def _find_smallest_number(numbers_map):
    smallest_number = ""
    nr_of_occurrances = 999_999_999_999_999

    for number, occurrances in numbers_map.items():
        if occurrances < nr_of_occurrances:
            nr_of_occurrances = occurrances
            smallest_number = number

    return smallest_number


def _get_numbers_map(text):
    numbers_map = {}
    for line in _parse_lines(text):
        if numbers_map.get(line):
            numbers_map[line] += 1
        else:
            numbers_map[line] = 1
    return numbers_map


def _parse_lines(text: str):
    for line in text.splitlines():
        yield line
