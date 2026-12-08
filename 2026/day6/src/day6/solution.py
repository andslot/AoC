from pathlib import Path
from collections import defaultdict, deque
from itertools import combinations
from fractions import Fraction

import pprint

def build_grid(data_input: list[str]) -> defaultdict[int, set]:
    grid = defaultdict(set)
    for data in data_input:
        f, t = data.split('-')
        f = int(f)

        for d in map(int, t.split(',')):
            grid[f].add(d)
            grid[d].add(f)

    return grid

def part1(data_input: list[str]) -> int:
    grid = build_grid(data_input)

    while len(grid.keys()) > 1:
        degree = [(k, len(v)) for k, v in grid.items()]
        available_idx = [i for i, deg in degree if deg == 4]
        new_grid = {}
        for i, deg in degree:
            if deg == 4:
                new_grid[i] = [num for num in grid[i] if num in available_idx]

        grid = new_grid.copy()

    return list(grid.keys())[0]



def part2(data_input: list[str]):
    grid = build_grid(data_input)

    corners = [n for n in grid if len(grid[n]) == 2]

    assert len(corners) == 4, f"Expected 4 corners, got {len(corners)}"

    def bfs(start):
        distances = {start: 0}
        queue = deque([start])

        while queue:
            current = queue.popleft()

            for neighbor in grid[current]:
                if neighbor not in distances:
                    distances[neighbor] = distances[current] + 1
                    queue.append(neighbor)
        return distances

    distances = {c: bfs(c) for c in corners}

    c1, c2 = min(combinations(corners, 2), key=lambda pair: distances[pair[0]][pair[1]])

    width = distances[c1][c2]

    grid_coords = {}

    for node in grid:
        d1 = distances[c1][node]
        d2 = distances[c2][node]

        u = (d1 - d2 + width) // 2
        v = d1 - u

        grid_coords[node] = (u, v)

    anchors = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }

    u1, v1 = grid_coords[1]
    u2, v2 = grid_coords[2]
    u3, v3 = grid_coords[3]

    x1, y1 = anchors[1]
    x2, y2 = anchors[2]
    x3, y3 = anchors[3]

    du2, dv2 = u2 - u1, v2 - v1
    du3, dv3 = u3 - u1, v3 - v1

    det = du2 * dv3 - du3 * dv2
    assert det != 0

    Ax = Fraction((x2 - x1) * dv3 - (x3 - x1) * dv2, det)
    Bx = Fraction(du2 * (x3 - x1) - du3 * (x2 - x1), det)

    Ay = Fraction((y2 - y1) * dv3 - (y3 - y1) * dv2, det)
    By = Fraction(du2 * (y3 - y1) - du3 * (y2 - y1), det)

    # 7. Calculate light 2026
    u, v = grid_coords[2026]

    x = x1 + (u - u1) * Ax + (v - v1) * Bx
    y = y1 + (u - u1) * Ay + (v - v1) * By


    return x, y


if __name__ == "__main__":
    path = Path(__file__).parent.resolve()

    with open(path / 'input.txt', 'r') as f:
        lines = [line.strip() for line in f.readlines()]
        print(part1(lines))
        print(part2(lines))