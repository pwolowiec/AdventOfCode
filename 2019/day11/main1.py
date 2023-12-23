from itertools import permutations

from intcode11 import Intcode
from my_tools import *


def main():
    intcode = Intcode('input.txt')
    runner = intcode.run()

    grid = AdaptiveGrid('.', False)

    painted_at_least_once = set()
    painted_white = set()

    coords = Coords(0, 0)
    direction = Coords(1, 0)
    while True:
        current_color = int(coords in painted_white)
        intcode.input_values([current_color])
        data, is_done = next(runner)
        new_color, turn_clockwise = data
        painted_at_least_once.add(coords)

        if new_color == 1:
            painted_white.add(coords)
            grid.set(coords, '#')
        elif coords in painted_white:
            painted_white.remove(coords)
            grid.set(coords, '.')

        if turn_clockwise == 0:
            direction = direction.rotated_counterclockwise()
        else:
            direction = direction.rotated_clockwise()
        coords += direction

        tmp = grid.get(coords)
        grid.set(coords, 'o')
        print(grid)
        grid.set(coords, tmp)

        if is_done:
            break

    print(len(painted_at_least_once))


if __name__ == '__main__':
    print()
    main()
