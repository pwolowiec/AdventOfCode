from my_tools import *


def main():
    lines = get_lines('input2.txt')

    grid = OldGrid(lines)
    grid.add_border('.')

    print(grid)

    count = 0
    for y in range(grid.height):
        for x in range(grid.width):
            for neighbour in Coords(y, x).four_neighbours():
                if grid.grid[neighbour] != '#':
                    break
            else:
                count += y * x
    print(count)


if __name__ == '__main__':
    print()
    main()
