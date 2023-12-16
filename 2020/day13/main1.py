from math import inf

from my_tools import *


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    time = int(lines[0])
    busses = [int(b) for b in lines[1].split(',') if b != 'x']

    earliest = (inf, 0)

    for bus in busses:
        next_time = bus - time % bus
        if next_time < earliest[0]:
            earliest = (next_time, bus)
    print(earliest)
    print(earliest[0] * earliest[1])


if __name__ == '__main__':
    print()
    main()
