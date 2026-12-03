def build_grid(data: list[str]) -> list[list[int]]:
    grid = [[0] * len(s.strip()) for s in data]

    for row in range(len(grid)):
        for col in range(len(grid[row])):
            grid[row][col] = int(data[row][col] == '#')
    
    return grid

def get_points(data: list[str]) -> set[tuple[int, int]]:
    points = set()

    for y in range(len(data)):
        for x in range(len(data[y])):
            if data[y][x] == '#':
                points.add((x, y))

    return points

def part1(data: list[str]) -> int:
    points = get_points(data)

    squares = set()

    for x1, y1 in points:
        for x2, y2 in points:
            if (x1, y1) >= (x2, y2):
                continue

            B = (x1, y2)
            D = (x2, y1)

            if  abs(x2 - x1) != abs(y2 - y1):
                continue

            if B in points and D in points:
                squares.add(tuple(sorted([
                    (x1, y1), (x2, y2), B, D
                ])))
                
    return len(squares)

def part2(data: list[str]) -> int:
    points = get_points(data)

    squares = set()

    for x1, y1 in points:
        for x2, y2 in points:
            if (x1, y1) >= (x2, y2):
                continue

            bx2 = x1 + x2 - (y2 - y1)
            by2 = y1 + y2 + (x2 - x1)

            dx2 = x1 + x2 + (y2 - y1)
            dy2 = y1 + y2 - (x2 - x1)

            if bx2 % 2 and by2 % 2 and dx2 % 2 and dy2 % 2:
                continue

            B = (bx2 // 2, by2  // 2)
            D = (dx2 // 2, dy2 // 2)

            if B in points and D in points:
                squares.add(tuple(sorted([
                    (x1, y1), (x2, y2), B, D
                ])))
    return len(squares)


if __name__ == "__main__":
    with open("input.txt", 'r') as f:
        data = f.readlines()
        print(part1(data))
        print(part2(data))