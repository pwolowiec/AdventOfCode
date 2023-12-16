from intcode19 import Intcode
from my_tools import *


def main():
    grid = AdaptiveGrid(' ')

    total = 0
    for y in range(50):
        for x in range(50):
            intcode = Intcode('input.txt')
            runner = intcode.run()
            next(runner)
            intcode.input_value(x)
            next(runner)
            intcode.input_value(y)
            next(runner)
            data = next(runner)[0]
            total += data
            if data == 0:
                grid.add(Coords(y, x), '.')
            else:
                grid.add(Coords(y, x), '#')

    print(grid)
    print(total)


if __name__ == '__main__':
    print()
    main()
