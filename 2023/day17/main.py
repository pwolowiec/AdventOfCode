import heapq
import math
from collections import namedtuple

from my_tools import *


def node_to_int(node):
    return int(node.value)


Path = namedtuple('Path', ['coords', 'prev', 'horizontal', 'vertical'])
CostPath = namedtuple('CostPath', ['cost', 'path'])


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    grid = Grid(lines)
    grid.apply_to_all(node_to_int)
    grid.add_border(math.inf)

    print(evaluate(grid, 1, 3))
    print(evaluate(grid, 4, 10))


def evaluate(grid, min_distance, max_distance):
    start_coords = Coords(0, 0)
    end_coords = Coords(grid.height - 1, grid.width - 1)

    start_cost_path = CostPath(0, Path(start_coords, start_coords, 0, 0))

    heap = [start_cost_path]
    visited = set()
    while len(heap) > 0:
        cost_path = heapq.heappop(heap)
        cost, path = cost_path
        if path in visited:
            continue
        if cost == math.inf:
            continue

        if path.coords == end_coords:
            if path.horizontal >= min_distance or path.vertical >= min_distance:
                return cost
        visited.add(path)
        for neighbour in get_neighbours(path, min_distance, max_distance):
            neighbour_cost = cost + grid.value(neighbour.coords)
            if neighbour_cost != math.inf:
                heapq.heappush(heap, CostPath(neighbour_cost, neighbour))


def get_neighbours(path, min_distance, max_distance):
    coords, prev, horizontal, vertical = path
    for neighbour_direction in Coords.four_neighbour_directions():
        neighbour = coords + neighbour_direction
        if neighbour == prev:
            continue
        if neighbour_direction.x == 0:
            if ((vertical == 0 and horizontal >= min_distance) or
                    (horizontal == 0 and vertical < max_distance)):
                yield Path(neighbour, coords, 0, vertical + 1)
        if neighbour_direction.y == 0 and horizontal <= max_distance:
            if ((horizontal == 0 and vertical >= min_distance) or
                    (vertical == 0 and horizontal < max_distance)):
                yield Path(neighbour, coords, horizontal + 1, 0)


if __name__ == '__main__':
    print()
    main()
