from my_tools import *


def main():
    lines = get_lines('input2.txt')

    grid = OldGrid(lines)

    print(grid)

    start = None
    end = None
    for coords, value in grid.grid.items():
        if value == 'S':
            start = coords
        elif value == 'E':
            end = coords

    distances = {start: 0}

    queue = [start]
    while len(queue) > 0:
        coords = queue.pop(0)
        if coords == end:
            print(distances[coords])
            break

        for neighbour in coords.four_neighbours():
            if grid.grid[neighbour] != '#' and neighbour not in distances:
                distances[neighbour] = distances[coords] + 1
                queue.append(neighbour)


if __name__ == '__main__':
    print()
    main()
