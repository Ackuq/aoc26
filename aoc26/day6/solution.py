from collections import defaultdict

Graph = dict[int, set[int]]


def part1(graph: Graph) -> None:
    corners = [a for a in graph if len(graph[a]) == 2]
    queue = corners
    visited = set(corners)
    remaining = set(graph).difference(corners)
    while len(remaining) != 1:
        current = queue.pop(0)
        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                remaining.discard(neighbor)
                queue.append(neighbor)
    print(f"Part 1: {remaining.pop()}")


transforms = [
    lambda x, y: (x, y),
    lambda x, y: (-y, x),
    lambda x, y: (-x, -y),
    lambda x, y: (y, -x),
    lambda x, y: (-x, y),
    lambda x, y: (x, -y),
    lambda x, y: (y, x),
    lambda x, y: (-y, -x),
]


def part2(graph: Graph) -> None:
    goal = 2026
    coords = [(1, (47, 30)), (2, (29, 59)), (3, (56, 35))]

    corner = next(a for a in graph if len(graph[a]) == 2)
    e1, e2 = list(graph[corner])
    pos = {corner: (0, 0), e1: (1, 0), e2: (0, 1)}
    queue = [e1, e2]

    while queue:
        u = queue.pop(0)
        ux, uy = pos[u]
        for p in graph[u]:
            if p not in pos:
                continue
            px, py = pos[p]
            dx, dy = ux - px, uy - py
            for nxt in graph[u]:
                if nxt in pos:
                    continue
                # Straight line
                if len(graph[nxt] & graph[p]) == 1:
                    pos[nxt] = (ux + dx, uy + dy)
                    queue.append(nxt)
                    continue
                # Curved
                for v in graph[nxt]:
                    if v in pos and v != u:
                        # Take the one shared neighbor of u and v2
                        cx, cy = pos[((graph[u] & graph[v]) - {nxt}).pop()]
                        vx, vy = pos[v]
                        pos[nxt] = (ux + vx - cx, uy + vy - cy)
                        queue.append(nxt)
                        break

    a, (ax, ay) = coords[0]

    for T in transforms:
        tax, tay = T(*pos[a])
        off_x, off_y = ax - tax, ay - tay

        if all(
            (T(*pos[k])[0] + off_x, T(*pos[k])[1] + off_y) == g_xy
            for k, g_xy in coords[1:]
        ):
            tx, ty = T(*pos[goal])
            print("Part 2:", tx + off_x, ty + off_y)
            return


def main(lines: list[str]) -> None:
    graph: dict[int, set[int]] = defaultdict(set)
    for line in lines:
        left, right = line.split("-")
        for light in right.split(","):
            graph[int(left)].add(int(light))
            graph[int(light)].add(int(left))
    part1(graph)
    part2(graph)
