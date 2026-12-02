import math
from collections import Counter


def part1(lines: list[str]) -> None:
    numbers = [int(char) for char in lines]
    counter = Counter(numbers)
    top_3 = counter.most_common(3)
    print(f"Part 1: {math.prod(x for x, _y in top_3)}")


def part2(lines: list[str]) -> None:
    numbers = [int(char) for char in lines]
    counter = Counter(numbers)
    bottom_3 = sorted(counter.items(), key=lambda a: a[1])[:3]
    print(f"Part 2: {math.prod(x for x, _y in bottom_3)}")


def main(lines: list[str]) -> None:
    part1(lines)
    part2(lines)
