def shortest_pattern(s):
    n = len(s)

    for length in range(1, n + 1):
        pattern = ['?'] * length
        valid = True

        for i, char in enumerate(s):
            if char == '?':
                continue

            pos = i % length

            if pattern[pos] == '?':
                pattern[pos] = char
            elif pattern[pos] != char:
                valid = False
                break

        if valid:
            return len(pattern)

    return n

def part1(data_input: list[str]) -> int:
    result = 0
    for line in lines:
        result += shortest_pattern(line)
    return result


def part2(data_input: list[str]) -> int:
    line = ''.join(data for data in data_input)
    return shortest_pattern(line)


if __name__ == "__main__":
    with open("input.txt", 'r') as f:
        lines = [line.strip() for line in f.readlines()]
        print(part1(lines))
        print(part2(lines))

    f.close()