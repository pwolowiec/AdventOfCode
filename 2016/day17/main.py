from hashlib import md5

from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    for line in lines:
        shortest_path, longest_path_len = solve(line)
        print(shortest_path)
        print(longest_path_len)
        print()


def solve(prefix):
    grid = OldGrid(['....'] * 4)
    grid.add_border('#')

    end = Coords(3, 3)
    directions = 'UDLR'

    shortest_path = None
    longest_path_len = 0

    bfs_queue = [(Coords(0, 0), '')]
    while bfs_queue:
        coords, text = bfs_queue.pop(0)
        if coords == end:
            longest_path_len = max(longest_path_len, len(text))
            if shortest_path is None:
                shortest_path = text
            continue
        code = md5((prefix + text).encode()).hexdigest()[:4]
        doors_is_open = {directions[i]: digit in 'bcdef' for i, digit in enumerate(code)}

        for direction in directions:
            if not doors_is_open[direction]:
                continue

            neighbour = coords + Coords.from_ULDR(direction)
            if grid.value(neighbour) == '#':
                continue

            bfs_queue.append((neighbour, text + direction))

    return shortest_path, longest_path_len


if __name__ == '__main__':
    print()
    main()
