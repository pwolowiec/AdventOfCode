from my_tools import *


def main():
    lines = get_lines('input.txt')

    print(part1(lines))
    print(part2(lines))


def part1(lines):
    counter = 0
    for line in lines:
        numbers = extract_numbers(line)
        if sum(numbers) > 2 * max(numbers):
            counter += 1
    return counter


def part2(lines):
    counter = 0
    for i in range(0, len(lines), 3):
        numbers3 = [extract_numbers(line) for line in lines[i:i + 3]]
        for j in range(3):
            numbers = [numbers3[k][j] for k in range(3)]
            if sum(numbers) > 2 * max(numbers):
                counter += 1
    return counter


if __name__ == '__main__':
    print()
    main()
