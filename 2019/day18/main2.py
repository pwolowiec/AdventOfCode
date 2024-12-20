from copy import copy

from my_tools import *


def main():
    # lines = get_lines('example2.txt')  # 72
    lines = get_lines('input2.txt')  # 1818 is too high

    grid = OldGrid(lines)

    # print(grid)

    start_coords = []
    key_count = 0
    for c, v in grid.get_all_items():
        if v == '@':
            start_coords.append(c)
        elif v != '#' and v.islower():
            key_count += 1

    print(bfs(grid, key_count, start_coords))


def bfs(grid, key_count, start_coords):
    visited = {(tuple(start_coords), '')}
    queue = [(start_coords, i, '', 0) for i in range(4)]
    while len(queue) > 0:
        (all_coords, current_robot, keys, distance) = queue.pop(0)

        # print(f'({all_coords[0].x:2} {all_coords[0].y:2}) '
        #       f'({all_coords[1].x:2} {all_coords[1].y:2}) '
        #       f'({all_coords[2].x:2} {all_coords[2].y:2}) '
        #       f'({all_coords[3].x:2} {all_coords[3].y:2}) {distance:4} {keys}')
        print(f'{distance:4}')

        coords = all_coords[current_robot]
        for neighbour in coords.four_neighbours():
            value = grid.value(neighbour)
            if value == '#':
                continue
            elif value.isupper() and value.lower() not in keys:
                continue

            new_distance = distance + 1

            new_coords = copy(all_coords)
            new_coords[current_robot] = neighbour

            if value.islower() and value not in keys:
                new_keys = list(keys) + [value]
                new_keys.sort()
                new_keys = ''.join(new_keys)
                if len(new_keys) == key_count:
                    return new_distance

                situation = (tuple(new_coords), new_keys)
                if situation not in visited:
                    visited.add(situation)
                    for i in range(4):
                        queue.append((new_coords, i, new_keys, new_distance))
            else:
                situation = (tuple(new_coords), keys)
                if situation not in visited:
                    visited.add(situation)
                    queue.append((new_coords, current_robot, keys, new_distance))


if __name__ == '__main__':
    print()
    main()
