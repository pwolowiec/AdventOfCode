from intcode19 import Intcode
from my_tools import *


def main():
    grid = AdaptiveGrid(' ')

    start = Coords(905, 1045)

    border_width = 2

    for y in range(100):
        for x in range(100):
            if border_width <= y < 100 - border_width and border_width <= x < 100 - border_width:
                continue
            intcode = Intcode('input.txt')
            runner = intcode.run()
            next(runner)
            intcode.input_value(start.x + x)
            next(runner)
            intcode.input_value(start.y + y)
            next(runner)
            data = next(runner)[0]
            if data == 0:
                grid.set(Coords(y, x), '.')
            else:
                grid.set(Coords(y, x), '#')

    print(grid)
    print(start.x * 10000 + start.y)


if __name__ == '__main__':
    print()
    main()
