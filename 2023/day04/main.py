from my_tools import *


def process_numbers(winning):
    s = set()
    for x in winning.split(' '):
        if x != '':
            s.add(int(x))
    return s


def matches_of(line):
    _, line = line.split(': ')
    winning, actual = line.split(' | ')
    winning = process_numbers(winning)
    actual = process_numbers(actual)

    return len(winning.intersection(actual))


def part1(lines):
    total = 0
    for line in lines:
        matches = matches_of(line)
        if matches != 0:
            total += 2 ** (matches - 1)
    return total


def part2(lines):
    cards = [1] * len(lines)
    for i, line in enumerate(lines):
        m = matches_of(line)
        for j in range(m):
            cards[i + 1 + j] += cards[i]
    return sum(cards)


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    print(part1(lines))
    print(part2(lines))


if __name__ == '__main__':
    print()
    main()
