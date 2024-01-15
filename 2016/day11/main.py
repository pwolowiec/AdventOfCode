import copy
from functools import lru_cache

from my_tools import *


def main():
    part1 = (
        '##........',
        '..#.#.#.#.',
        '...#.#.#.#',
        '..........'
    )
    part2 = (
        '######........',
        '......#.#.#.#.',
        '.......#.#.#.#',
        '..............'
    )
    print(get_min_steps(part1))
    print(get_min_steps(part2))


def get_min_steps(floors):
    answer = '#' * len(floors[0])
    bfs_queue = [(0, floors, 0)]
    moves = set()
    while bfs_queue:
        time, floors, elevator = bfs_queue.pop(0)
        floors = sort_floors(floors)
        if (floors, elevator) in moves:
            continue
        moves.add((floors, elevator))
        if floors[-1] == answer:
            return time
        for f, e in get_valid_moves(floors, elevator):
            bfs_queue.append((time + 1, f, e))


def sort_floors(floors):
    code = encode(floors)
    code.sort()
    return decode(code)


def encode(floors):
    data_size = len(floors[0]) // 2
    code = []
    for i in range(data_size):
        a, b = 0, 0
        for j, floor in enumerate(floors):
            if floor[2 * i] == '#':
                a = j
            if floor[2 * i + 1] == '#':
                b = j
        code.append((a, b))
    return code


def decode(code):
    data_size = len(code)
    floors = []
    for f in range(4):
        floor = ''
        for i in range(data_size):
            for k in [0, 1]:
                if code[i][k] == f:
                    floor += '#'
                else:
                    floor += '.'
        floors.append(floor)
    return tuple(floors)


def get_valid_moves(floors, elevator):
    data_size = len(floors[0])
    valid_moves = []
    for i in range(data_size):
        if floors[elevator][i] == '.':
            continue
        for j in range(i, data_size):
            if floors[elevator][j] == '.':
                continue
            old_floor = changed_floor(floors[elevator], i, j, '.')
            if not is_valid(old_floor):
                continue
            for k in [-1, 1]:
                new_elevator = elevator + k
                if 0 <= new_elevator <= 3:
                    new_floor = changed_floor(floors[new_elevator], i, j, '#')
                    if not is_valid(new_floor):
                        continue

                    move = list(floors)
                    move[elevator] = old_floor
                    move[new_elevator] = new_floor
                    move = tuple(move)
                    valid_moves.append((move, new_elevator))

    return valid_moves


@lru_cache
def is_valid(floor):
    data_size = len(floor) // 2
    for i in range(data_size):
        if floor[2 * i + 1] == '.':
            continue
        if floor[2 * i] == '#':
            continue
        if all(floor[2 * j] == '.' for j in range(data_size)):
            continue
        return False
    return True


def changed_floor_step(f, i, c):
    return f[:i] + c + f[i + 1:]


def changed_floor(f, i, j, c):
    return changed_floor_step(changed_floor_step(f, i, c), j, c)


def print_status(floors, elevator):
    for i, floor in enumerate(floors):
        if i == elevator:
            print(i, floor, 'E')
        else:
            print(i, floor)
    print()


if __name__ == '__main__':
    print()
    main()
