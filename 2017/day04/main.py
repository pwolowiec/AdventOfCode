from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    print(part1(lines))
    print(part2(lines))


def part1(lines):
    total = 0
    for line in lines:
        line = line.split(' ')
        unique = set(line)
        if len(line) == len(unique):
            total += 1
    return total


def part2(lines):
    total = 0
    for line in lines:
        line = [''.join(sorted(word)) for word in line.split(' ')]
        unique = set(line)
        if len(line) == len(unique):
            total += 1
    return total


if __name__ == '__main__':
    print()
    main()
