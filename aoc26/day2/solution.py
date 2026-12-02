POSITIONS = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def calc(chars: str) -> int:
    curr_pos = 0
    total_steps = 0
    for char in chars:
        next_pos = POSITIONS[char]
        total_steps += (next_pos - curr_pos) % 6 or 6
        curr_pos = next_pos
    return total_steps


def part1(lines: list[str]) -> None:
    print(f"Part 1: {calc(lines[0])}")


SORT_ORDER = {char: (6 - value) % 6 for char, value in POSITIONS.items()}


def part2(lines: list[str]) -> None:
    arranged = sorted(lines[0], key=lambda a: SORT_ORDER[a])
    print(f"Part 2: {calc(''.join(arranged))}")


def main(lines: list[str]) -> None:
    part1(lines)
    part2(lines)
