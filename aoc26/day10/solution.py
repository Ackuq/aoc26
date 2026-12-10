import heapq
import sys
from collections import defaultdict

Coord = tuple[int, int]

# start, end, positions
Puzzle = tuple[Coord, Coord, set[Coord]]

Input = list[list[Puzzle]]


def parse_input(lines: list[str]) -> Input:
    input: Input = []
    empty_indicies = [i for i, line in enumerate(lines) if line == ""] + [len(lines)]
    y_first = 0
    for end in empty_indicies:
        y_end = end - 1
        filled_indices = [
            x
            for x in range(1, len(lines[y_first]))
            if all(lines[y][x] == "#" for y in range(y_first, y_end))
        ]
        puzzles: list[Puzzle] = []
        x_start = 0
        for x_end in filled_indices:
            robot: Coord
            crystal: Coord
            coords = set()
            for x in range(x_start, x_end):
                for y in range(y_first, y_end):
                    char = lines[y][x]
                    if char == "@":
                        robot = (x, y)
                    if char == "S":
                        crystal = (x, y)
                    if char != "#":
                        coords.add((x, y))
            puzzles.append((robot, crystal, coords))  # type: ignore
            x_start = x_end
        input.append(puzzles)
        y_first = end + 1
    return input


MOVES = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def bfs(start: Coord, goal: Coord, grid: set[Coord]):
    visited = {start}
    queue = [(0, start)]
    while queue:
        distance, curr = queue.pop(0)
        x, y = curr

        for dx, dy in MOVES:
            nxt = x + dx, y + dy
            if nxt == goal:
                return distance + 1
            if nxt in grid and nxt not in visited:
                visited.add(nxt)
                queue.append((distance + 1, nxt))

    raise Exception("Unreachable")  # noqa: TRY002


def part1(input: Input) -> None:
    res = 1
    for puzzle in input:
        s = sum(bfs(robot, crystal, coords) for robot, crystal, coords in puzzle)
        res *= s
    print(f"Part 1: {res}")


def get_distances(start: Coord, grid: set[Coord]):
    queue = [(0, start)]
    distances = {start: 0}
    while queue:
        distance, curr = queue.pop(0)
        x, y = curr

        for dx, dy in MOVES:
            nxt = x + dx, y + dy
            if nxt in grid and nxt not in distances:
                distances[nxt] = distance
                queue.append((distance + 1, nxt))
    return distances


CombinedCoord = tuple[Coord, ...]


def reconstruct_path(came_from: dict[CombinedCoord, CombinedCoord], current: CombinedCoord):
    res = 0
    while current in came_from:
        current = came_from[current]
        res += 1
    return res


def a_star(puzzles: list[Puzzle]) -> int:
    distances = [get_distances(goal, grid) for _, goal, grid in puzzles]
    goal = tuple(goal for _, goal, _ in puzzles)

    def h(start: CombinedCoord):
        return max(distances[i][start[i]] for i in range(len(puzzles)))

    start = tuple(start for start, _, _ in puzzles)
    open_set: list[tuple[int, CombinedCoord]] = []
    came_from: dict[CombinedCoord, CombinedCoord] = {}

    g_score = defaultdict[CombinedCoord, int](lambda: sys.maxsize)
    g_score[start] = 0

    f_score = defaultdict[CombinedCoord, int](lambda: sys.maxsize)
    f_score[start] = h(start)

    heapq.heappush(open_set, (f_score[start], start))
    while open_set:
        _, current = heapq.heappop(open_set)
        if current == goal:
            return reconstruct_path(came_from, current)
        for dx, dy in MOVES:
            neighbor = tuple(
                (x + dx, y + dy) if (x + dx, y + dy) in puzzles[i][2] else (x, y)
                for i, (x, y) in enumerate(current)
            )
            tentative_g_score = g_score[current] + 1
            if tentative_g_score < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g_score
                f_score[neighbor] = tentative_g_score + h(neighbor)
                heapq.heappush(open_set, (f_score[neighbor], neighbor))

    raise Exception("Not reachable")  # noqa: TRY002


def part2(input: Input) -> None:
    res = 1
    for puzzles in input:
        res *= a_star(puzzles)
    print(f"Part 2: {res}")


def main(lines: list[str]) -> None:
    input = parse_input(lines)
    part1(input)
    part2(input)
