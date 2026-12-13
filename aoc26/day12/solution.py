import heapq
import re
import sys
from collections import defaultdict

Coord = tuple[int, int]
Mundane = set[Coord]
Recursive = dict[Coord, str]

Input = dict[str, tuple[Recursive, Mundane]]


def parse_input(lines: list[str]) -> tuple[Input, int]:
    i = 0

    input: Input = {}

    chunks: list[list[str]] = []
    chunk = []
    for line in lines:
        if not line:
            if not chunk:
                continue
            chunks.append(chunk)
            chunk = []
            continue
        chunk.append(line)
    chunks.append(chunk)
    n = len(chunks[1])
    for i in range(0, len(chunks), 3):
        room_str, recursive_str, mundane_str = chunks[i : i + 3]
        room_match = re.match(r"Room \"(.)\":", room_str[0])
        assert room_match is not None
        room = room_match.group(1)
        recursive_grid = {
            (x, y): char for y, row in enumerate(recursive_str) for x, char in enumerate(row)
        }
        mundane_grid = {
            (x, y)
            for y, row in enumerate(mundane_str)
            for x, char in enumerate(list(row))
            if char == "."
        }
        input[room] = (recursive_grid, mundane_grid)

    return input, n


DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def mundane_bfs(
    grid: Mundane, door_to_direction: dict[Coord, Coord]
) -> dict[tuple[Coord, Coord], int]:
    result: dict[tuple[Coord, Coord], int] = {}
    for coord, direction in door_to_direction.items():
        visited = {coord}
        queue = [(coord, 0)]
        while queue:
            current, dist = queue.pop(0)
            if current in door_to_direction and current != coord:
                result[(direction, door_to_direction[current])] = dist
            x, y = current
            for dx, dy in DIRECTIONS:
                neighbor = (x + dx, y + dy)
                if neighbor not in grid or neighbor in visited:
                    continue
                visited.add(neighbor)
                queue.append((neighbor, dist + 1))
    return result


RecursiveCoord = tuple[int, int, Coord]
RecursiveGraph = dict[RecursiveCoord, set[tuple[RecursiveCoord, int]]]


def recursive_djikstra(
    edges: RecursiveGraph, door_to_direction: dict[Coord, Coord]
) -> dict[tuple[Coord, Coord], int]:
    result: dict[tuple[Coord, Coord], int] = {}
    for coord, direction in door_to_direction.items():
        source = (*coord, direction)
        pq = []
        dist = defaultdict[RecursiveCoord, int](lambda: sys.maxsize)
        dist[source] = 0
        heapq.heappush(pq, (0, source))
        while pq:
            d, curr = heapq.heappop(pq)
            if d > dist[curr]:
                continue
            for v, weight in edges[curr]:
                if dist[v] > d + weight:
                    dist[v] = d + weight
                    heapq.heappush(pq, (dist[v], v))
        for coord2, direction2 in door_to_direction.items():
            if coord2 == coord:
                continue
            other = *coord2, direction2
            if other in dist:
                result[(direction, direction2)] = dist[other]

    return result


def part1(input: Input, n: int) -> None:
    dists: dict[str, dict[tuple[Coord, Coord], int]] = {}
    door_to_direction = {(n // 2 * (1 + x), n // 2 * (1 + y)): (x, y) for (x, y) in DIRECTIONS}

    for room, (_, mundane) in input.items():
        dists[room] = mundane_bfs(mundane.copy(), door_to_direction)

    for _ in range(9):
        new_dists = {}
        for name, (recursive, _) in input.items():
            edges: RecursiveGraph = defaultdict(set)
            for (x, y), char in recursive.items():
                for (d1, d2), dist in dists[char].items():
                    edges[(x, y, d1)].add(((x, y, d2), dist))
                for dx, dy in DIRECTIONS:
                    if (x + dx, y + dy) in recursive:
                        edges[(x, y, (dx, dy))].add(((x + dx, y + dy, (-dx, -dy)), 1))
            new_dists[name] = recursive_djikstra(edges, door_to_direction)
        dists = new_dists

    print(f"Part 1: {dists['T'][(-1, 0), (1, 0)]}")


def main(lines: list[str]) -> None:
    input, n = parse_input(lines)
    part1(input, n)
