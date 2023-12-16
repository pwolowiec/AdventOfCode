import math
import time

from my_tools import *


def main():
    # lines = get_lines('example.txt')
    # lines = get_lines('example2.txt')
    # lines = get_lines('example3.txt')
    lines = get_lines('input.txt')

    instructions = lines[0].replace('R', '1').replace('L', '0')
    instructions = [int(x) for x in instructions]

    m = {}
    for line in lines[2:]:
        a, bc = line.split(' = (')
        b, c = bc.split(', ')
        c = c[:-1]
        m[a] = [b, c]

    print(part1(instructions, m))
    print(part2(instructions, m))


def part1(instructions, m):
    location = 'AAA'
    for c in integers_from(0):
        location = m[location][instructions[c % len(instructions)]]
        if location == 'ZZZ':
            return c + 1


def part2(instructions, m):
    locations = []
    for location in m:
        if location[2] == 'A':
            locations.append(location)

    times = []
    for starting_location in locations:
        cycle = get_cycle(instructions, m, starting_location)
        times.append(cycle)

    return math.lcm(*times)


def get_cycle(instructions, m, starting_location):
    location = starting_location
    for c in integers_from(0):
        location = m[location][instructions[c % len(instructions)]]
        if location[2] == 'Z':
            return c + 1


if __name__ == '__main__':
    print()
    main()
