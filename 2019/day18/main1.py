from my_tools import *


def main():
    # lines = get_lines('example.txt')  # 132
    lines = get_lines('input.txt')

    grid = OldGrid(lines)

    # print(grid)

    start_coords = None
    key_count = 0
    for c, v in grid.get_all_items():
        if v == '@':
            start_coords = c
        elif v != '#' and v.islower():
            key_count += 1

    visited = {(start_coords, '')}
    queue = [(start_coords, '', 0)]

    while len(queue) > 0:
        (coords, keys, distance) = queue.pop(0)

        # print(f'({coords.x:2} {coords.y:2}) {distance:2} {keys}')

        if len(keys) == key_count:
            print(distance)
            break
        for neighbour in coords.four_neighbours():
            value = grid.value(neighbour)
            if value == '#':
                continue
            elif value.isupper() and value.lower() not in keys:
                continue

            new_keys = keys
            if value.islower() and value not in keys:
                new_keys = list(new_keys) + [value]
                new_keys.sort()
                new_keys = ''.join(new_keys)

            situation = (neighbour, new_keys)
            if situation not in visited:
                visited.add(situation)
                queue.append((neighbour, new_keys, distance + 1))


if __name__ == '__main__':
    print()
    main()
