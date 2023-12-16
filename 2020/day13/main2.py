from math import lcm

from my_tools import *


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    busses = list(map(int, lines[1].replace('x', '1').split(',')))

    t = 0
    distance = 1

    for index, bus in enumerate(busses):
        while (t + index) % bus != 0:
            t += distance
        distance = lcm(distance, bus)
        # print(bus, t)

    print()
    print(t)


if __name__ == '__main__':
    print()
    main()
