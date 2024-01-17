from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    data = parse_lines(lines)

    print(part1(data))
    print(part2(data))


def parse_lines(lines):
    data = dict()
    for line in lines:
        a, b = extract_numbers(line)
        data[a] = b
    return data


def part1(data):
    value = 0
    for i in range(max(data) + 1):
        if i in data and i % (2 * (data[i] - 1)) == 0:
            value += i * data[i]
    return value


def part2(data):
    for i in integers_from(0):
        if solve(data, i):
            return i


def solve(data, delay):
    for i in range(max(data) + 1):
        if i in data and (delay + i) % (2 * (data[i] - 1)) == 0:
            return False
    return True


if __name__ == '__main__':
    print()
    main()
