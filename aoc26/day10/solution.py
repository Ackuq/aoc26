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
                    if char == ".":
                        coords.add((x, y))
            puzzles.append((robot, crystal, coords))  # type: ignore
            x_start = x_end
        input.append(puzzles)
        y_first = end + 1
    return input


MOVES = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def bfs(start: Coord, goal: Coord, empty: set[Coord]):
    visited = {start}
    queue = [(0, start)]
    while queue:
        distance, curr = queue.pop(0)
        x, y = curr

        for dx, dy in MOVES:
            nxt = x + dx, y + dy
            if nxt == goal:
                return distance + 1
            if nxt in empty and nxt not in visited:
                visited.add(nxt)
                queue.append((distance + 1, nxt))

    raise Exception("Unreachable")  # noqa: TRY002


def part1(input: Input) -> None:
    res = 1
    for puzzle in input:
        sum = 0
        for robot, crystal, coords in puzzle:
            sum += bfs(robot, crystal, coords)
        res *= sum
    print(f"Part 1: {res}")


def part2(input: Input) -> None:
    pass


def main(lines: list[str]) -> None:
    input = parse_input(lines)
    part1(input)
    part2(input)
