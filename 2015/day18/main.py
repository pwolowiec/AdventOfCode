from my_tools import *


def add_corners(grid):
    grid.node(Coords(0, 0)).value = '#'
    grid.node(Coords(grid.height - 1, 0)).value = '#'
    grid.node(Coords(0, grid.width - 1)).value = '#'
    grid.node(Coords(grid.height - 1, grid.width - 1)).value = '#'


def main():
    # lines, no_of_steps = get_lines('example.txt'), 4
    # lines, no_of_steps = get_lines('example.txt'), 5
    lines, no_of_steps = get_lines('input.txt'), 100

    # is_part2 = False
    is_part2 = True

    grid = OldGrid(lines)
    grid.add_border(' ')
    if is_part2:
        add_corners(grid)

    def life(node: OldGrid.Node):
        neighbours = sum([1 for n in node.eight_neighbours() if n.value == '#'])
        if neighbours == 3:
            return '#'
        if node.value == '#' and neighbours == 2:
            return '#'
        return '.'

    for _ in range(no_of_steps):
        # print(grid)
        grid.apply_to_all(life)
        if is_part2:
            add_corners(grid)
    # print(grid)

    print(grid.count('#'))


if __name__ == '__main__':
    print()
    main()
