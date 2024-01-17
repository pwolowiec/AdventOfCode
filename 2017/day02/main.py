from my_tools import *


def main():
    # lines = get_lines('example.txt')
    # lines = get_lines('example2.txt')
    lines = get_lines('input.txt')

    print(part1(lines))
    print(part2(lines))


def part1(lines):
    total = 0
    for line in lines:
        numbers = extract_numbers(line)
        total += max(numbers) - min(numbers)
    return total


def part2(lines):
    total = 0
    for line in lines:
        numbers = extract_numbers(line)
        for a in numbers:
            for b in numbers:
                if a != b and a % b == 0:
                    total += a // b
    return total


if __name__ == '__main__':
    print()
    main()
