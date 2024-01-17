from my_tools import *


def main():
    lines = get_lines('input.txt')

    number = lines[0]

    print(part1(number))
    print(part2(number))


def part1(number):
    total = 0
    for a, b in zip(number, number[1:] + number[:1]):
        if a == b:
            total += int(a)
    return total


def part2(number):
    total = 0
    size = len(number) // 2
    for a, b in zip(number, number[size:] + number[:size]):
        if a == b:
            total += int(a)
    return total


if __name__ == '__main__':
    print()
    main()
