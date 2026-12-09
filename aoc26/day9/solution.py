Grid = list[list[str]]
Coord = tuple[int, int]


LEFT = (-1, 0)
RIGHT = (1, 0)
UP = (0, -1)
DOWN = (0, 1)
ALL_DIRECTIONS = {UP, RIGHT, DOWN, LEFT}

MAPPINGS: dict[str, set[Coord]] = {
    "-": {LEFT, RIGHT},
    "|": {UP, DOWN},
    "F": {RIGHT, DOWN},
    "L": {RIGHT, UP},
    "7": {LEFT, DOWN},
    "J": {LEFT, UP},
}


def get_options(curr: tuple[int, int], grid: Grid):
    x, y = curr
    options = []
    for option, delta in MAPPINGS.items():
        works = True
        for dx, dy in delta:
            x2, y2 = x + dx, y + dy
            if x2 < 0 or x2 == len(grid[0]) or y2 < 0 or y2 == len(grid):
                works = False
                break
            char = grid[y2][x2]
            if char == ".":
                continue
            if char == "#" or (-dx, -dy) not in MAPPINGS[char]:
                works = False
                break
        # Check other squares, they cannot point into this this
        for dx, dy in ALL_DIRECTIONS.difference(delta):
            x2, y2 = x + dx, y + dy
            if x2 < 0 or x2 == len(grid[0]) or y2 < 0 or y2 == len(grid):
                continue
            char = grid[y2][x2]
            if char in MAPPINGS and (-dx, -dy) in MAPPINGS[char]:
                works = False
                break
        if not works:
            continue
        options.append(option)

    return options


def print_grid(grid: Grid) -> None:
    for row in grid:
        print("".join(row))
    print("\n")


PRINT_TIMES = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def print_times(grid: Grid):
    res = 0
    for y, row in enumerate(grid):
        for x, char in enumerate(row):
            if char in PRINT_TIMES:
                position_factor = 1 + y + x * 1000
                res += PRINT_TIMES[char] * position_factor
    return res


def part1(grid: Grid) -> None:
    damaged = {(x, y) for y, row in enumerate(grid) for x, char in enumerate(row) if char == "."}
    while damaged:
        new_damaged = damaged.copy()
        for current in damaged:
            options = get_options(current, grid)
            if len(options) == 1:
                new_damaged.remove(current)
                grid[current[1]][current[0]] = options[0]
        # print_grid(grid)
        if damaged == new_damaged:
            break
        damaged = new_damaged
    res = print_times(grid)
    print(f"Part 1: {res}")


def part2(grid: Grid) -> None:
    # Result from part 1 is kept
    print_grid(grid)
    pass


def main(lines: list[str]) -> None:
    grid = [[char for char in list(row)] for row in lines]
    part1(grid)
    part2(grid)
