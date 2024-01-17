from copy import copy

from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    numbers = list(map(int, lines))

    print(part1(copy(numbers)))
    print(part2(copy(numbers)))


def part1(numbers):
    n = 0
    steps = 0
    while 0 <= n < len(numbers):
        new_n = n + numbers[n]
        numbers[n] += 1
        n = new_n
        steps += 1
    return steps


def part2(numbers):
    n = 0
    steps = 0
    while 0 <= n < len(numbers):
        new_n = n + numbers[n]
        if numbers[n] >= 3:
            numbers[n] -= 1
        else:
            numbers[n] += 1
        n = new_n
        steps += 1
    return steps


if __name__ == '__main__':
    print()
    main()
