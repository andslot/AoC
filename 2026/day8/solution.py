

def part1(seed: str, start: int, length: int) -> str:
    password = seed.strip()
    i = 0
    amount = 1
    while len(password) < start + length:
        new_pass = password[i:i+amount]
        password += new_pass[::-1]
        i += 1
        amount += 1

    return password[start-1:start-1 + length]


def part2(seed: str, start: int, length: int) -> str:
    from math import isqrt

    def get_char(seed, position):
        m = len(seed)
        
        while position >= m:
            q = position - m
            k = (isqrt(8 * q + 1) - 1) // 2
            j = q - k * (k + 1) // 2
            position = 2 * k - j

        return seed[position]

    seed = seed.strip()
    
    return "".join(get_char(seed, p) for p in range(start - 1, start - 1 + length))


if __name__ == "__main__":
    with open('input.txt', 'r') as f:
        lines = f.readlines()
        seed, start, length = [line.split(': ')[1] for line in lines]
        print(part1(seed, int(start), int(length)))
        print(part2(seed, int(start) + 100000000000000, int(length)))