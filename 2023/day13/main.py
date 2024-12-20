from my_tools import *


def main():
    # blocks = get_blocks_of_lines('example.txt')
    blocks = get_blocks_of_lines('input.txt')

    # print(part1(blocks))
    print(part2(blocks))


def part1(blocks):
    total = 0
    for block in blocks:
        total += evaluate(block)
    return total


def evaluate(block):
    return sum(get_reflections(OldGrid(block)))


def get_reflections(grid):
    x = rows_above_the_reflection(grid, 100)
    grid.rotate_clockwise()
    x += rows_above_the_reflection(grid, 1)
    grid.rotate_counterclockwise()
    return x


def rows_above_the_reflection(grid, multiplier):
    code = [encode(grid.row(i)) for i in grid.y_range()]
    size = len(code)

    x = []
    for i in range(1, size):
        left = max(0, 2 * i - size)
        right = min(2 * i, size)
        if code[left:i] == list(reversed(code[i:right])):
            x.append(i * multiplier)
    return x


def part2(blocks):
    total = 0
    for block in blocks:
        total += evaluate2(block)
    return total


def evaluate2(block):
    grid = OldGrid(block)

    s1 = set(get_reflections(grid))

    for y, x in grid.yx_range():
        coords = Coords(y, x)
        flip_value(grid, coords)
        s2 = set(get_reflections(grid)) - s1
        if len(s2) != 0:
            return sum(s2)
        flip_value(grid, coords)
    return 0


def flip_value(grid, coords):
    if grid.value(coords) == '#':
        grid.set_value(coords, '.')
    else:
        grid.set_value(coords, '#')


def encode(row):
    x = 0
    c = 1
    for symbol in row:
        if symbol == '#':
            x += c
        c *= 2
    return x


if __name__ == '__main__':
    print()
    main()
