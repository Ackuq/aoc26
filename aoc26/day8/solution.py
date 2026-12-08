import math


def part1(lines: list[str]) -> None:
    seed = lines[0].removeprefix("Seed: ")
    start = int(lines[1].removeprefix("Password start: "))
    length = int(lines[2].removeprefix("Password length: "))

    extended = seed[:]
    i = 0
    while len(extended) < start + length:
        extended += extended[i : i + i + 1][::-1]
        i += 1
    password = extended[start - 1 : start + length - 1]
    print(f"Part 1: {password}")


def part2(lines: list[str]) -> None:
    seed = lines[0].removeprefix("Seed: ")
    start = int(lines[1].removeprefix("Password start: ")) + 100000000000000
    length = int(lines[2].removeprefix("Password length: "))

    # Calculate the step of which the password is
    step = math.ceil(0.5 * (math.sqrt((8 * start) + 1) - 1))
    extended = seed[:]

    last_pos_in_step = int((step * (step + 1)) / 2) - 1
    # Distance between the last position of the step and where it originated from
    distance_last_pos = int((step * (step - 1)) / 2) - 1

    res = ""
    for pos in range(start, start + length):
        # Distance between last digit and current one
        pos_diff = last_pos_in_step - pos
        distance_last_digit = distance_last_pos - pos_diff * 2
        pos_origin = len(seed) + pos - distance_last_digit
        i = 0
        while len(extended) - 1 < pos_origin:
            extended += extended[i : i + i + 1][::-1]
            i += 1
        res += extended[pos_origin]
    print("Part 2:", res)


def main(lines: list[str]) -> None:
    part1(lines)
    part2(lines)
