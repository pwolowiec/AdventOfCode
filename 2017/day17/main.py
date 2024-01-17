from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    n = int(lines[0])

    print(part1(n))
    print(part2(n))


def part1(n):
    steps = 2017
    values = [0]
    position = 0
    for i in range(steps):
        position = (position + n) % len(values) + 1
        values.insert(position, i + 1)
    answer = values[position + 1]
    return answer


def part2(n):
    steps = 50000000
    value = 0
    position = 0
    for i in range(steps):
        position = (position + n) % (i + 1) + 1
        if position == 1:
            value = i + 1
    return value


if __name__ == '__main__':
    print()
    main()
