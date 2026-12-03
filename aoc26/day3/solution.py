from itertools import combinations

Grid = list[list[str]]
Point = tuple[int, int]


def part1(lines: list[str]) -> None:
    points: list[Point] = [
        (x, y) for y, row in enumerate(lines) for x, col in enumerate(row) if col == "#"
    ]
    pairs = combinations(points, 2)
    count = 0
    for a, b in pairs:
        if a[1] != b[1]:
            continue
        dx = a[0] - b[0]
        c = (a[0], a[1] + dx)
        d = (b[0], b[1] + dx)
        if c in points and d in points:
            count += 1
    print(f"Part 1: {count}")


def part2(lines: list[str]) -> None:
    count = 0
    points: list[Point] = [
        (x, y) for y, row in enumerate(lines) for x, col in enumerate(row) if col == "#"
    ]
    pairs = combinations(points, 2)
    for (x1, y1), (x2, y2) in pairs:
        dx = x2 - x1
        dy = y2 - y1
        if dx <= 0 and dy < 0:
            continue
        if (x1 - dy, y1 + dx) in points and (x2 - dy, y2 + dx) in points:
            count += 1
    print(f"Part 2: {count // 2}")


def main(lines: list[str]) -> None:
    part1(lines)
    part2(lines)
