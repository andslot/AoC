

def parse(data_input: list[str]) -> dict:
    coordinates = {}
    for line in data_input:
        splitted = line.split(' ')
        p = splitted
        if "at" in line:
            coordinates[p] = (map(int, splitted[-1].split(',')))
        elif "from" in line:
            coordinates[p] = (splitted[2].split(','), splitted[-1])
        elif "between" in line:
            coordinates[p] = (splitted[-3], splitted[-1])

def part1(data_input: list[str]) -> str:

    return ""


def part2(data_input: list[str]) -> str:

    return ""


if __name__ == "__main__":
    with open('test.txt', 'r') as f:
        lines = f.readlines()
        print(part1(lines))
        print(part2(lines))