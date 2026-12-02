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
