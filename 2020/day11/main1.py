from copy import deepcopy

from my_tools import *


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    grid = OldGrid(lines)
    grid.add_border('.')

    # print(grid)

    has_changed = True
    while has_changed:
        has_changed = False
        new_grid = deepcopy(grid)
        for coords, seat in grid.get_all_items():
            if seat == '.':
                continue
            count = list(grid.get_neighbours(coords)).count('#')
            if seat == 'L' and count == 0:
                has_changed = True
                new_grid.grid[coords] = '#'
            elif seat == '#' and count > 3:
                has_changed = True
                new_grid.grid[coords] = 'L'
        grid = new_grid
        # print(grid)

    print(sum(map(lambda x: 1 if x[1] == '#' else 0, grid.get_all_items())))


if __name__ == '__main__':
    print()
    main()
