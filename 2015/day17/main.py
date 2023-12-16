import math

from my_tools import *


def main():
    lines, goal = get_lines('example.txt'), 25
    # lines, goal = get_lines('input.txt'), 150

    values = list(map(int, lines))

    print(f'Part 1:{part1(goal, values)}')
    print(f'Part 2:{part2(goal, values)}')


def part1(goal, values):
    return list(map(sum, powerset(values))).count(goal)


def part2(goal, values):
    min_count = math.inf
    for subset in powerset(values):
        if sum(subset) == goal:
            min_count = min(min_count, len(subset))

    count = 0
    for subset in powerset(values):
        if len(subset) == min_count and sum(subset) == goal:
            count += 1
    return count


if __name__ == '__main__':
    print()
    main()
