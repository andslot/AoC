PRINT_FACTOR = lambda y, x: (1 + y + 1000 * x)
TILES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

def make_board(data_input: list[str]) -> list[list[str]]:
    board = []
    
    for line in data_input:
        row = []
        for s in line:
            row.append(s)
        board.append(row)

    return board

def print_board(board: list[list[str]]) -> None:
    for row in board:
        print(row)

def part1(board: list[list[str]]) -> int:
    width = len(board[0])
    height = len(board)
    
    # Find corners

    corners = [(0, 0), (0, width-1), (height-1, 0), (height-1, width-1)]
    
    # Place corners
    for (y, x), trace in zip(corners, ["F", "7", "L", "J"]):
        if board[y][x] == "#":
            continue

        board[y][x] = trace

    print_board(board)
    # Find constructions

    # Place around construction and print
    return 0



# def part2(board: list[list[str]]) -> int:

#     return 0


if __name__ == "__main__":
    with open("test.txt", "r") as f:
        lines = [line.strip() for line in f.readlines()]
        damaged_board = make_board(lines)
        print_board(damaged_board)
        print()
        print(part1(damaged_board))