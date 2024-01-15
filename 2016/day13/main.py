from my_tools import *


def main():
    # lines, end_x, end_y = get_lines('example.txt'), 7, 4
    lines, end_x, end_y = get_lines('input.txt'), 31, 39

    special_number = int(lines[0])

    print(part1(special_number, Coords(end_y, end_x)))
    print(part2(special_number))


def part1(special_number, end):
    start = Coords(1, 1)
    bfs_queue = [(start, 0)]
    visited = set()
    while bfs_queue:
        coords, time = bfs_queue.pop(0)
        if coords == end:
            return time
        if is_wall(coords, special_number):
            continue
        if coords in visited:
            continue
        visited.add(coords)
        for neighbour in coords.four_neighbours():
            bfs_queue.append((neighbour, time + 1))


def part2(special_number):
    start = Coords(1, 1)
    bfs_queue = [(start, 0)]
    visited = set()
    while bfs_queue:
        coords, time = bfs_queue.pop(0)
        if time > 50:
            return len(visited)
        if is_wall(coords, special_number):
            continue
        if coords in visited:
            continue
        visited.add(coords)
        for neighbour in coords.four_neighbours():
            bfs_queue.append((neighbour, time + 1))


def is_wall(coords, special_number):
    if coords.y < 0 or coords.x < 0:
        return True
    y, x = coords.y, coords.x
    value = x * x + 3 * x + 2 * x * y + y + y * y + special_number
    return bin(value).count('1') % 2 == 1


if __name__ == '__main__':
    print()
    main()
