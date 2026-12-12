def part1(lines: list[str]) -> None:
    lines = [
        line.removeprefix("acc = ") + " else acc" if "if" in line else line.removeprefix("acc = ")
        for line in lines
    ]
    acc = 2026
    for line in lines:
        acc = eval(line.removeprefix("acc = "))
    print(f"Part 1: {acc}")


def part2(lines: list[str]) -> None:
    pass


def main(lines: list[str]) -> None:
    part1(lines)
    part2(lines)
