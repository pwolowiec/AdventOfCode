import itertools

from my_tools import *


def main():
    # lines, targets = get_lines('example.txt'), ['1', '2', '3', '4']
    lines, targets = get_lines('input.txt'), ['1', '2', '3', '4', '5', '6', '7']

    # end = []
    end = ['0']

    grid = OldGrid(lines)

    best_times = dict()

    for a in ['0'] + targets:
        for b in ['0'] + targets:
            best_times[(a, b)] = get_best_time(grid, a, b)

    best = math.inf
    for order in list(itertools.permutations(targets)):
        order = list(order)
        order_time = 0
        for a, b in zip(['0'] + order, order + end):
            order_time += best_times[(a, b)]
        best = min(best, order_time)
    print(best)


def get_best_time(grid, a, b):
    start = get_start(grid, a)
    visited = set()

    bfs_queue = [(start, 0)]
    while bfs_queue:
        coords, time = bfs_queue.pop(0)
        if grid.value(coords) == '#':
            continue
        if coords in visited:
            continue
        visited.add(coords)
        if grid.value(coords) == b:
            return time
        for neighbour in coords.four_neighbours():
            bfs_queue.append((neighbour, time + 1))


def get_start(grid, symbol):
    for coords, value in grid.get_all_items():
        if value == symbol:
            return coords


if __name__ == '__main__':
    print()
    main()
