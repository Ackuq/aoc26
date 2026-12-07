import re
from functools import cache
from typing import Literal, cast

import numpy as np
from scipy.sparse import lil_array
from scipy.sparse.linalg import lsqr

Coord = tuple[int, int]
Offset = tuple[Coord, str]
Between = tuple[str, str]

Rule = (
    tuple[Literal["coord"], Coord]
    | tuple[Literal["offset"], Offset]
    | tuple[Literal["between"], Between]
)


class Node:
    value: Rule


def parse(line: str) -> tuple[str, Rule]:
    if match := re.match(r"^(.*) is at (.*)$", line):
        x, y = match.group(2).split(",")
        return match.group(1), ("coord", (int(x), int(y)))
    if match := re.match(r"^(.*) is (.*) from (.*)$", line):
        x, y = match.group(2).split(",")
        return match.group(1), ("offset", ((int(x), int(y)), match.group(3)))
    if match := re.match(r"^(.*) is between (.*) and (.*)$", line):
        return match.group(1), ("between", (match.group(2), match.group(3)))

    raise Exception("Not possible")  # noqa: TRY002


@cache
def solve(mapping: frozendict[str, Rule], current: str) -> Coord:
    type, value = mapping[current]

    if type == "coord":
        return cast(Coord, value)
    if type == "between":
        left = solve(mapping, cast(str, value[0]))
        right = solve(mapping, cast(str, value[1]))
        return ((left[0] + right[0]) // 2, (left[1] + right[1]) // 2)
    if type == "offset":
        left = cast(Coord, value[0])
        right = solve(mapping, cast(str, value[1]))
        return (left[0] + right[0], left[1] + right[1])

    raise Exception("Not reachable")  # noqa: TRY002


def part1(lines: list[str]) -> None:
    mapping: dict[str, Rule] = {}
    for line in lines:
        id, value = parse(line)
        mapping[id] = value

    res = solve(frozendict(mapping), "SHOVEL")  # type: ignore
    print(f"Part 1: {res[0]},{res[1]}")


Rule2 = (
    tuple[Literal["coord"], str, Coord, None]
    | tuple[Literal["offset"], str, *Offset]
    | tuple[Literal["between"], str, *Between]
)


def part2(lines: list[str]) -> None:
    rules: list[Rule2] = []
    all_sets = set[str]()
    for line in lines:
        id, (type, (a, b)) = parse(line)
        rules.append(cast(Rule2, (type, id, a, b)))
        all_sets.add(id)
        if isinstance(a, str):
            all_sets.add(a)
        if isinstance(b, str):
            all_sets.add(b)

    ids = list(all_sets)
    indicies = {id: i for i, id in enumerate(ids)}
    n = len(ids)
    m = len(rules)

    A = lil_array((m, n), dtype=float)
    bx = np.zeros(m, dtype=int)
    by = np.zeros(m, dtype=int)

    def add_equation(lhs: dict[str, float], rhs_x: float, rhs_y: float, row: int):
        for var, coeff in lhs.items():
            A[row, indicies[var]] += coeff
        bx[row] = rhs_x
        by[row] = rhs_y

    for i, (type, root, a, b) in enumerate(rules):
        if type == "coord":
            add_equation({root: 1.0}, float(cast(int, a)), float(cast(int, b)), i)
        elif type == "between":
            add_equation({root: 1.0, cast(str, a): -0.5, cast(str, b): -0.5}, 0.0, 0.0, i)
        elif type == "offset":
            offset = cast(Coord, a)
            add_equation({root: 1.0, cast(str, b): -1.0}, float(offset[0]), float(offset[1]), i)

    A_csr = A.tocsr()
    x = lsqr(A_csr, bx, atol=1e-10, btol=1e-10)[0]
    y = lsqr(A_csr, by, atol=1e-10, btol=1e-10)[0]
    res = dict(zip(ids, zip(x, y)))["X"]
    print(f"Part 2: {round(res[0])},{round(res[1])}")


def main(lines: list[str]) -> None:
    part1(lines)
    part2(lines)
