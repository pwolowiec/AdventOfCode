from queue import PriorityQueue

from my_tools import *


def find_path(grid):
    visited = set()
    queue = PriorityQueue()
    queue.put((0, Coords(0, 0),))
    while not queue.empty():
        distance, coords = queue.get()
        if grid[coords] == 'E':
            return distance
        if coords in visited:
            continue
        visited.add(coords)

        for neighbour in coords.four_neighbours():
            if neighbour not in visited and grid[neighbour] != '#':
                queue.put((distance + 1, neighbour))


def main():
    # lines, size, steps = get_lines('example.txt'), 7, 12
    lines, size, steps = get_lines('input.txt'), 71, 1024

    grid = Grid(['.'*size]*size, default_symbol='#')

    print(part1(grid, lines[:steps]))
    print(part2(grid, lines))


def part1(grid, lines):
    for line in lines:
        x, y = extract_numbers(line)
        grid[(y, x)] = '#'
    grid[grid.high - Coords(1, 1)] = 'E'
    path = find_path(grid)
    return path


def part2(grid, lines):
    grid[grid.high - Coords(1, 1)] = 'E'
    for line in lines:
        x, y = extract_numbers(line)
        grid[(y, x)] = '#'
        if find_path(grid) is None:
            return line


if __name__ == '__main__':
    print()
    main()
