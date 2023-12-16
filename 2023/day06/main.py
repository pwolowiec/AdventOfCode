import re

from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    time = get_numbers(lines[0])
    distance = get_numbers(lines[1])

    print(part1(time, distance))

    time = get_the_number(lines[0])
    distance = get_the_number(lines[1])

    print(part2(time, distance))


def get_numbers(line):
    return [int(match.group()) for match in re.finditer('[0-9]+', line)]


def get_the_number(line):
    return int(''.join([(match.group()) for match in re.finditer('[0-9]+', line)]))


def part1(time, distance):
    total = 1
    for t, d in zip(time, distance):
        total *= ways_to_win(t, d)
    return total


def part2(time, distance):
    return ways_to_win(time, distance)


def ways_to_win(time, distance):
    c = 0
    for i in range(time):
        if (time - i) * i > distance:
            c += 1
    return c


if __name__ == '__main__':
    print()
    main()
