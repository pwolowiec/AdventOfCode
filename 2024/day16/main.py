from queue import PriorityQueue, Queue

from my_tools import *

MOVE_COST = 1
TURN_COST = 1000


def main():
    # lines = get_lines('example.txt')
    # lines = get_lines('example2.txt')
    lines = get_lines('input.txt')

    grid = Grid(lines)

    # print(part1(grid))
    print(part2(grid))


def part1(grid):
    start = grid.find_first('S')
    queue = PriorityQueue()
    visited = set()
    queue.put((0, start, Coords.east))
    while not queue.empty():
        (cost, coords, direction) = queue.get()
        if grid[coords] == 'E':
            return cost
        visited.add((coords, direction))
        for new_direction in [direction.rotated_clockwise(), direction.rotated_counterclockwise()]:
            if (coords, new_direction) not in visited:
                queue.put((cost + TURN_COST, coords, new_direction))
        new_coords = coords + direction
        if grid[new_coords] != '#':
            if (new_coords, direction) not in visited:
                queue.put((cost + MOVE_COST, new_coords, direction))

def part2(grid):
    start = grid.find_first('S')
    root = (start, Coords(0, 0))
    queue = PriorityQueue()
    visited = set()
    previous = defaultdict(lambda: set())
    costs = defaultdict(int)
    queue.put((0, (start, Coords.east), root))

    best_elems = set()
    best_cost = float('inf')

    while not queue.empty():
        (cost, elem, parent) = queue.get()
        if elem in visited:
            if costs[elem] == cost:
                previous[elem].add(parent)
            continue

        visited.add(elem)
        previous[elem].add(parent)
        costs[elem] = cost
        coords, direction = elem

        if cost > best_cost:
            break
        if grid[coords] == 'E':
            best_cost = cost
            best_elems.add(elem)

        for new_direction in [direction.rotated_clockwise(), direction.rotated_counterclockwise()]:
            new_cost = cost + TURN_COST
            new_elem = (coords, new_direction)
            if new_elem not in visited:
                queue.put((new_cost, new_elem, elem))
            elif costs[new_elem] == new_cost:
                previous[new_elem].add(elem)
        new_coords = coords + direction
        if grid[new_coords] != '#':
            if (new_coords, direction) not in visited:
                queue.put((cost + MOVE_COST, (new_coords, direction), elem))

    marked = set()
    quque = Queue()
    for elem in best_elems:
        quque.put(elem)
    while not quque.empty():
        elem = quque.get()
        (coords, direction) = elem
        marked.add(coords)
        for p in previous[(coords, direction)]:
            if p != root:
                quque.put(p)

    for coords in marked:
        grid[coords] = 'O'

    # print(grid)

    return len(marked)

if __name__ == '__main__':
    print()
    main()
