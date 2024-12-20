import copy
from collections import deque

from my_tools import *


def main():
    # lines, s = get_lines('example.txt'), 'F'
    # lines, s = get_lines('example2.txt'), 'F'
    # lines, s = get_lines('example3.txt'), '7'
    lines, s = get_lines('input.txt'), '|'

    grid = OldGrid(lines)

    starting_coords = grid.find_first('S')
    grid.set_value(starting_coords, s)

    print(part1(grid, starting_coords))
    print(part2(grid, starting_coords))


def part1(grid, starting_coords):
    visited = set()
    visited.add(starting_coords)
    bfs_queue = deque()
    bfs_queue.append(starting_coords)
    steps = 0
    while len(bfs_queue) > 0:
        steps += 1
        coords = bfs_queue.popleft()
        for neighbour in Coords.from_pipe(grid.value(coords)):
            neighbour_coords = coords + neighbour
            if neighbour_coords not in visited:
                visited.add(neighbour_coords)
                bfs_queue.append(neighbour_coords)
    return steps // 2


def part2(grid, starting_coords):
    grid = extend_grid(grid)
    starting_coords *= 3
    starting_coords += Coords(1, 1)

    main_pipe = set()
    main_pipe.add(starting_coords)
    dfs_stack = deque()
    dfs_stack.append(starting_coords)
    while len(dfs_stack) > 0:
        coords = dfs_stack.pop()
        for neighbour in Coords.from_pipe(grid.value(coords)):
            neighbour_coords = coords + neighbour
            if neighbour_coords not in main_pipe:
                main_pipe.add(neighbour_coords)
                dfs_stack.append(neighbour_coords)

    for c in main_pipe:
        grid.set_value(c, 'X')
    grid.add_border('X')

    zero = Coords(0, 0)
    dfs_stack = deque()
    dfs_stack.append(zero)
    while len(dfs_stack) > 0:
        coords = dfs_stack.pop()
        for neighbour in coords.four_neighbours():
            if grid.value(neighbour) != 'X':
                grid.set_value(neighbour, 'X')
                dfs_stack.append(neighbour)

    inside = {}
    for coords, value in grid.get_all_items():
        if value != 'X':
            coords //= 3
            if coords not in inside:
                inside[coords] = 0
            inside[coords] += 1

    count = sum([value // 9 for value in inside.values()])

    # print(grid)

    return count


def extend_grid(grid):
    extended_grid = copy.deepcopy(grid)
    for coords, value in grid.get_all_items():
        coords *= 3
        extended_value = extend_pipe(value)
        for i in range(3):
            for j in range(3):
                extended_grid.add_node(coords.y + i, coords.x + j, extended_value[i][j])
    extended_grid.height *= 3
    extended_grid.width *= 3
    return extended_grid


def extend_pipe(pipe):
    return {
        '.': [['.', '.', '.'],
              ['.', '.', '.'],
              ['.', '.', '.']],
        '|': [['.', '|', '.'],
              ['.', '|', '.'],
              ['.', '|', '.']],
        '-': [['.', '.', '.'],
              ['-', '-', '-'],
              ['.', '.', '.']],
        'L': [['.', '|', '.'],
              ['.', 'L', '-'],
              ['.', '.', '.']],
        'J': [['.', '|', '.'],
              ['-', 'J', '.'],
              ['.', '.', '.']],
        '7': [['.', '.', '.'],
              ['-', '7', '.'],
              ['.', '|', '.']],
        'F': [['.', '.', '.'],
              ['.', 'F', '-'],
              ['.', '|', '.']]
    }[pipe]


if __name__ == '__main__':
    print()
    main()
