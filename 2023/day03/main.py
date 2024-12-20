import re

from my_tools import *


def symbol_is_present(grid, middle_y, start_x, end_x):
    for y in range(middle_y - 1, middle_y + 2):
        for x in range(start_x, end_x):
            v = grid.value(Coords(y, x))
            if not v.isnumeric() and v != '.':
                return True
    return False


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    grid = OldGrid(lines)
    grid.add_border('.')

    print(part1(grid))
    print(part2(grid))


def part1(grid):
    total = 0
    for row_index in grid.y_range():
        line = grid.row(row_index)

        for match in re.finditer('[0-9]+', line):
            if symbol_is_present(grid, row_index, match.start() - 1, match.end() + 1):
                total += int(match.group())
    return total


def part2(grid):
    cog_numbers = dict()

    for row_index in grid.y_range():
        line = grid.row(row_index)

        for match in re.finditer('[0-9]+', line):
            match_value = int(match.group())
            for y in range(row_index - 1, row_index + 2):
                for x in range(match.start() - 1, match.end() + 1):
                    coords = Coords(y, x)
                    if grid.value(coords) == '*':
                        if coords not in cog_numbers:
                            cog_numbers[coords] = []
                        cog_numbers[coords].append(match_value)

    total = 0

    for c in cog_numbers.values():
        if len(c) == 2:
            total += c[0] * c[1]

    return total


if __name__ == '__main__':
    print()
    main()
