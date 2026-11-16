import re
from typing import List, Callable, Dict

def solve(instructions: List[str], ops_map: Dict[str, Callable]) -> int:
    grid = [[0] * 1000 for _ in range(1000)]
    
    for instruct in instructions:
        ops = re.findall("turn on|toggle|turn off", instruct)[0]
        x, y = re.findall('\\d+,\\d+', instruct)
        x, y = tuple(map(int, x.split(","))), tuple(map(int, y.split(",")))

        for i in range(x[1], y[1]+1):
            for j in range(x[0], y[0]+1):
                grid[i][j] = ops_map[ops](grid[i][j])
        


    count = sum([sum(row) for row in grid])
    return count

if __name__ == "__main__":
    with open("input.txt", "r") as file:
        lines = file.readlines()
        ops_map = {"turn on": lambda x: 1, "turn off": lambda x: 0, "toggle": lambda x: not x}
        print(solve(lines, ops_map))
        ops_map = {"turn on": lambda x: x + 1, "turn off": lambda x: max(x-1, 0), "toggle": lambda x: x + 2}
        print(solve(lines, ops_map))