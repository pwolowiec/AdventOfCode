from my_tools import *


def main():
    # lines, max_valid = get_lines('example.txt'), 9
    lines, max_valid = get_lines('input.txt'), 4294967295

    blocked = [list(map(int, line.split('-'))) for line in lines]
    blocked.sort()

    print(part1(blocked))
    print(part2(blocked))


def part1(blocked):
    check = 0
    for low, high in blocked:
        if check < low:
            return check
        check = max(check, high + 1)


def part2(blocked):
    valid_count = 0
    check = 0
    for low, high in blocked:
        valid_count += max(0, low - check)
        check = max(check, high + 1)
    return valid_count


if __name__ == '__main__':
    print()
    main()
