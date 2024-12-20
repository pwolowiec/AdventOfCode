from fractions import Fraction
from math import gcd

from numpy import sign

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
    print(max_value)


if __name__ == '__main__':
    print()
    main()
