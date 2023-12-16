from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    numbers = [list(map(int, line.split(' '))) for line in lines]

    print(part1(numbers))
    print(part2(numbers))


def part1(all_numbers):
    s = 0
    for numbers in all_numbers:
        s += evaluate1(numbers)
    return s


def evaluate1(numbers):
    last_numbers = []
    while not all(n == 0 for n in numbers):
        last_numbers.append(numbers[-1])
        numbers = [b - a for a, b in zip(numbers, numbers[1:])]
    return sum(last_numbers)


def part2(all_numbers):
    s = 0
    for numbers in all_numbers:
        s += evaluate2(numbers)
    return s


def evaluate2(numbers):
    first = []
    while not all(n == 0 for n in numbers):
        first.append(numbers[0])
        numbers = [b - a for a, b in zip(numbers, numbers[1:])]

    s = 0
    for i, n in enumerate(first):
        s += (-1)**i * n
    return s


if __name__ == '__main__':
    print()
    main()
