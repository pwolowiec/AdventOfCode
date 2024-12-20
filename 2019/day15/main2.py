from my_tools import *


def main():
    lines = get_lines('input2.txt')

    grid = OldGrid(lines)

    print(grid)

    start = None
    end = None
    for coords, value in grid.grid.items():
        if value == 'E':
            start = coords

    distances = {start: 0}

    max_distance = 0
    queue = [start]
    while len(queue) > 0:
        coords = queue.pop(0)
        max_distance = max(max_distance, distances[coords])

        for neighbour in coords.four_neighbours():
            if grid.grid[neighbour] != '#' and neighbour not in distances:
                distances[neighbour] = distances[coords] + 1
                queue.append(neighbour)
    print(max_distance)

if __name__ == '__main__':
    print()
    main()
