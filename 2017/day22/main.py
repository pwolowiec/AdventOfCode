from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    tmp_grid = OldGrid(lines)
    grid = AdaptiveGrid('.')
    for coords, value in tmp_grid.get_all_items():
        grid.set(coords, value)

    position = (grid.high - grid.low) // 2
    direction = Coords.north()

    print(part1(grid, position, direction, 10000))
    print(part2(grid, position, direction, 10000000))


def part1(grid, position, direction, steps):
    total = 0
    for _ in range(steps):
        if grid.get(position) == '#':
            direction = direction.rotated_counterclockwise()
            grid.set(position, '.')
        else:
            direction = direction.rotated_clockwise()
            grid.set(position, '#')
            total += 1
        position += direction
    return total


def part2(grid, position, direction, steps):
    grid.empty_symbol = 1
    for coords in grid.all_coords():
        if grid.get(coords) == '.':
            grid.set(coords, 1)
        else:
            grid.set(coords, 3)

    total = 0
    for _ in range(steps):
        value = grid.get(position)
        for _ in range(value):
            direction = direction.rotated_clockwise()
        grid.set(position, (value - 1) % 4)
        if value == 0:
            total += 1
        position += direction
    return total


if __name__ == '__main__':
    print()
    main()
