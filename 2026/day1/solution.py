from typing import List

def part1(inputs: List[str]) -> int:
    distinct = set(inputs)
    inputs.sort()
    out = []
    for id in distinct:
        count = 0
        for i in inputs:
            if i == id:
                count += 1
        out.append((int(id), count))

    out.sort(key=lambda x: (-x[1], x[0]))
    output = 1
    for k, _ in out[:3]:
        output *= k

    return output

def part2(inputs: List[str]) -> int:
    ids = [int(id) for id in inputs]
    distinct = set(ids)
    ids.sort()
    out = []
    for id in distinct:
        count = 0
        for i in ids:
            if i == id:
                count += 1
        out.append((id, count))

    out.sort(key=lambda x: (-x[1], x[0]), reverse=True)
    output = 1
    for k, _ in out[:3]:
        output *= k

    return output


if __name__ == "__main__":
    with open("input.txt", 'r') as f:
        ids = f.readlines()
        print(part1(ids))
        print(part2(ids))

    f.close()