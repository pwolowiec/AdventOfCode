from collections import defaultdict

from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    print(part1(lines))
    print(part2(lines))


def part1(lines):
    list_a, list_b = [], []
    for line in lines:
        a, b = line.split()
        list_a.append(int(a))
        list_b.append(int(b))
    list_a.sort()
    list_b.sort()
    s = 0
    for a, b in zip(list_a, list_b):
        s += abs(a - b)
    return s


def part2(lines):
    set_a = set()
    count_b = defaultdict(lambda: 0)
    for line in lines:
        a, b = line.split()
        set_a.add(int(a))
        count_b[int(b)] += 1

    s = 0
    for a in set_a:
        s += a * count_b[a]
    return s


if __name__ == '__main__':
    print()
    main()
