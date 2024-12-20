from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    grid = OldGrid(lines)
    grid.add_border('#')

    # print(part1(grid))
    print(part2(grid))


def part1(grid):
    move_rocks(grid, Coords(-1, 0))
    return evaluate(grid)


def part2(grid):
    all_cycles = 1000000000
    situations = {}
    rocks_at_iteration = []
    for i in range(all_cycles):
        cycle(grid)
        rocks = get_all_rocks(grid)
        rocks_at_iteration.append(rocks)
        if rocks not in situations:
            situations[rocks] = i
        else:
            repeats_after = i - situations[rocks]
            answer = all_cycles - 1
            answer -= situations[rocks]
            answer %= repeats_after
            answer += situations[rocks]
            return evaluate_rocks(rocks_at_iteration[answer], grid.height)
    return 0


def get_all_rocks(grid):
    s = list()
    for coords, value in grid.get_all_items():
        if value == 'O':
            s.append(coords)
    return tuple(s)


def cycle(grid):
    move_rocks(grid, Coords(-1, 0))
    move_rocks(grid, Coords(0, -1))
    move_rocks(grid, Coords(1, 0), reverse=True)
    move_rocks(grid, Coords(0, 1), reverse=True)


def move_rocks(grid, direction, reverse=False):
    items = list(grid.get_all_items())
    if reverse:
        items = reversed(items)
    for coords, value in items:
        if value == 'O':
            while grid.value(coords + direction) == '.':
                grid.set_value(coords, '.')
                grid.set_value(coords + direction, 'O')
                coords += direction


def evaluate(grid):
    return (get_all_rocks(grid), grid.height)


def evaluate_rocks(rocks, height):
    total = 0
    for coords in rocks:
        total += height - coords.y
    return total


if __name__ == '__main__':
    print()
    main()
