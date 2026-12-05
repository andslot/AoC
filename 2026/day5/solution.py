from itertools import combinations_with_replacement, product
import math

def to_octal(decimal: int):
    octal = ''
    
    while (num := decimal // 8) != 0:
        octal = str(decimal % 8) + octal
        decimal = num


    return int(str(decimal % 8) + octal)

def parse_input(s: str):
    nums = s.strip().split(" ")

    return [num[1:-1] for num in nums]

def count(inp: str):
    operation = '0'
    for s in parse_input(inp):
        temp = operation

        if s == '?':
            continue
        
        if s == 'bksp':
            operation = operation[:-1] or '0'
        elif '->' in s:
            find, replace = s.split('->') 
            operation = operation.replace(find, replace)
        elif s == 'oct':
            operation = str(to_octal(int(operation)))
        elif s.startswith('/'):
            operation = str(int(operation) // int(s[1:]))
        elif s.startswith('*'):
            operation = str(int(operation) * int(s[1:]))
        elif len(s) == 1:
            operation = s if operation == '0' else operation + s

        if len(operation) > 4:
            operation = temp

    return int(operation)

def part1(data_input: list[str]):
    result = 0
    available_ops = parse_input(data_input[0])
    n = len(available_ops)

    possible = set()
    for i in range(n):
        for j in range(n):
            for k in range(n):
                possible.add((available_ops[i], available_ops[j], available_ops[k]))

    numbers = set()
    for ops in possible:
        numbers.add(count(f"[{ops[0]}] [{ops[1]}] [{ops[2]}]"))

    result = sum(numbers)
    return result

def apply_button(operation: str, s: str):
    temp = operation

    if s == 'bksp':
        operation = operation[:-1] or '0'
    elif '->' in s:
        find, replace = s.split('->')
        operation = operation.replace(find, replace)
    elif s == 'oct':
        operation = str(to_octal(int(operation)))
    elif s.startswith('/'):
        operation = str(int(operation) // int(s[1:]))
    elif s.startswith('*'):
        operation = str(int(operation) * int(s[1:]))
    elif len(s) == 1:
        operation = s if operation == '0' else operation + s

    if len(operation) > 4:
        operation = temp

    return operation

def part2(data_input: list[str]):
    available_obs = parse_input(data_input[0])
    possible = {0}
    frontier = {'0'}

    while frontier:
        next_frontier = set()

        for number in frontier:
            for obs in available_obs:
                result = int(apply_button(number, obs))

                if result not in possible:
                    possible.add(result)
                    next_frontier.add(str(result))

        frontier = next_frontier

    return sum(possible)


if __name__ == "__main__":
    with open('input.txt', 'r') as f:
        lines = f.readlines()
        print(part1(lines))
        print(part2(lines))