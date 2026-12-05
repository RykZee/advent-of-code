WAYPOINT_PATTERN = "roygbv"


def solve(program: str):
    current_position = "r"
    steps = 0
    for next_color in program:
        while True:
            steps += 1
            next_waypoint = _next_waypoint(current_position)
            current_position = next_waypoint
            if next_waypoint == next_color:
                break
    return steps


def solve_2(program: str):
    current_position = "r"
    waypoint_stats = _count_instructions_per_waypoint(program)
    total_distance = 0
    while program:
        _calculate_distances(current_position, waypoint_stats)
        farthest_waypoint = _get_farthest_waypoint(waypoint_stats)
        total_distance += waypoint_stats[farthest_waypoint]["distance"]
        waypoint_stats[farthest_waypoint]["amount"] -= 1
        total_distance += waypoint_stats[farthest_waypoint]["amount"] * 6

        program = program.replace(farthest_waypoint, "")
        current_position = farthest_waypoint
        waypoint_stats[farthest_waypoint]["amount"] = 0

    return total_distance


def _calculate_distances(
    current_position: str,
    waypoint_stats: dict[str, dict[str, int]],
) -> None:
    for waypoint in waypoint_stats:
        current_position_index = WAYPOINT_PATTERN.index(current_position)
        waypoint_index = WAYPOINT_PATTERN.index(waypoint)
        if waypoint_index == current_position_index:
            waypoint_stats[waypoint]["distance"] = 6
        else:
            waypoint_stats[waypoint]["distance"] = (
                waypoint_index - current_position_index
            ) % 6


def _count_instructions_per_waypoint(program: str) -> dict[str, dict[str, int]]:
    waypoint_stats = {}
    for waypoint in WAYPOINT_PATTERN:
        instruction_count = program.count(waypoint)
        waypoint_stats[waypoint] = {"amount": instruction_count}

    return waypoint_stats


def _get_farthest_waypoint(waypoint_stats: dict[str, dict[str, int]]) -> str:
    farthest_distance = -1
    farthest_waypoint = ""
    for waypoint, stats in waypoint_stats.items():
        if stats.get("distance", -1) > farthest_distance and stats["amount"] > 0:
            farthest_distance = stats["distance"]
            farthest_waypoint = waypoint
    return farthest_waypoint


def _next_waypoint(current_position: str):
    match current_position:
        case "r":
            return "o"
        case "o":
            return "y"
        case "y":
            return "g"
        case "g":
            return "b"
        case "b":
            return "v"
        case "v":
            return "r"
        case _:
            raise RuntimeError("Error with input, should not happen")
