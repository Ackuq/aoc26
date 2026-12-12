from typing import Literal, cast


def part1(lines: list[str], start: int) -> int:
    lines = [
        line.removeprefix("acc = ") + " else acc" if "if" in line else line.removeprefix("acc = ")
        for line in lines
    ]
    acc = start
    for line in lines:
        acc = eval(line.removeprefix("acc = "))
    return acc


# (add, x, cond, y)
Rules = tuple[bool, int, tuple[Literal[">", "<"], int] | None]


def parse_rules(lines: list[str]) -> list[Rules]:
    rules: list[Rules] = []
    for line in lines:
        first, _, second, *rest = line.split()[2:]
        add = first == "acc"
        x = int(first if second == "acc" else second)
        cond = None
        if rest:
            cond = (cast(Literal[">", "<"], rest[2]), int(rest[3]))
        rules.append((add, x, cond))
    return rules


Interval = tuple[int, int]


def calculate_step(intervals: list[Interval], add: bool, rhs: int):
    if add:
        return [(low - rhs, high - rhs) for low, high in intervals]
    return [(rhs - high, rhs - low) for low, high in reversed(intervals)]


def clip_lt(intervals: list[Interval], limit: int):
    res = []
    high_cap = limit - 1
    for low, high in intervals:
        if high <= high_cap:
            res.append((low, high))
            continue
        if low <= high_cap:
            res.append((low, high_cap))
            continue
        break
    return res


def clip_ge(intervals: list[Interval], limit: int):
    res = []
    for low, high in intervals:
        if low >= limit:
            res.append((low, high))
            continue
        if high >= limit:
            res.append((limit, high))
    return res


def merge_intervals(a: list[Interval], b: list[Interval]):
    merged = []
    i = j = 0
    len_a, len_b = len(a), len(b)

    while i < len_a or j < len_b:
        if j == len_b or (i < len_a and a[i][0] <= b[j][0]):
            lo, hi = a[i]
            i += 1
        else:
            lo, hi = b[j]
            j += 1

        if merged and merged[-1][1] + 1 >= lo:
            if hi > merged[-1][1]:
                merged[-1] = (merged[-1][0], hi)
        else:
            merged.append((lo, hi))

    return merged


def part2(lines: list[str]) -> None:
    rules = parse_rules(lines)
    intervals: list[Interval] = [(2026, 2026)]

    for add, rhs, cond in reversed(rules):
        if cond:
            op, bound = cond
            intervals_calculated = calculate_step(intervals, add, rhs)
            if op == "<":
                intervals_skipped = clip_ge(intervals, bound)
                intervals_calculated = clip_lt(intervals_calculated, bound)
            else:
                intervals_skipped = clip_lt(intervals, bound + 1)
                intervals_calculated = clip_ge(intervals_calculated, bound + 1)
            intervals = merge_intervals(intervals_skipped, intervals_calculated)
        else:
            intervals = calculate_step(intervals, add, rhs)

    result = sum(high - low + 1 for low, high in intervals)
    print(f"Part 2: {result}")


def main(lines: list[str]) -> None:
    res = part1(lines, 2026)
    print(f"Part 1: {res}")
    part2(lines)
