from fractions import Fraction
from math import gcd

from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    grid = OldGrid(lines)

    detects = dict()
    for y in range(grid.height):
        for x in range(grid.width):
            coords = Coords(y, x)
            if grid.value(coords) != '#':
                continue
            deltas = set()
            for target_y in range(grid.height):
                for target_x in range(grid.width):
                    target = Coords(target_y, target_x)
                    if grid.value(target) != '#':
                        continue
                    if target == coords:
                        continue
                    delta = target - coords
                    delta //= gcd(delta.y, delta.x)
                    deltas.add(delta)
            detects[coords] = len(deltas)

    max_value = max(detects.values())
    # print(max_value)

    center_coords = [coords for coords, value in detects.items() if value == max_value][0]

    deltas = set()
    target_map = dict()
    for target_y in range(grid.height):
        for target_x in range(grid.width):
            target = Coords(target_y, target_x)
            if grid.value(target) != '#':
                continue
            if target == center_coords:
                continue
            delta = target - center_coords
            simplified_delta = delta // gcd(delta.y, delta.x)
            if simplified_delta not in deltas:
                deltas.add(simplified_delta)
                target_map[simplified_delta] = delta
            else:
                if target_map[simplified_delta].distance() > delta.distance():
                    target_map[simplified_delta] = delta

    targets = target_map.values()

    grid.grid[center_coords] = 'X'
    for target in targets:
        grid.grid[target + center_coords] = 'o'

    print(grid)

    negpos_dict = {target: (0, Fraction(target.x, -target.y)) for target in targets if target.y < 0 and target.x >= 0}
    pospos_dict = {target: (1, Fraction(target.y, target.x)) for target in targets if target.y >= 0 and target.x > 0}
    posneg_dict = {target: (2, Fraction(-target.x, target.y)) for target in targets if target.y > 0 and target.x <= 0}
    negneg_dict = {target: (3, Fraction(-target.y, -target.x)) for target in targets if target.y <= 0 and target.x < 0}

    fraction_dict = negpos_dict | pospos_dict | posneg_dict | negneg_dict

    negpos = [f for i, f in negpos_dict.values()]
    pospos = [f for i, f in pospos_dict.values()]
    posneg = [f for i, f in posneg_dict.values()]
    negneg = [f for i, f in negneg_dict.values()]

    negpos.sort()
    pospos.sort()
    posneg.sort()
    negneg.sort()

    print(len(negpos))
    # print(len(negpos + pospos))
    # print(len(negpos + pospos + posneg))
    # print(len(negpos + pospos + posneg + negneg))

    number = 199 - len(negpos + pospos + posneg)
    important_fraction = negneg[number]

    print_asteroid(fraction_dict, targets, center_coords, important_fraction, 3)


def print_asteroid(fraction_dict, targets, center_coords, important_fraction, index):
    important_target = [target for target in targets if fraction_dict[target] == (index, important_fraction)][0]
    important_asteroid = important_target + center_coords
    print(f'({important_asteroid.x}, {important_asteroid.y}) {important_asteroid.x * 100 + important_asteroid.y}')


if __name__ == '__main__':
    print()
    main()
