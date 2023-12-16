from math import inf

from my_tools import *


def get_points(wire):
    points = dict()
    point = Coords(0, 0)
    steps = 0
    for instruction in wire:
        d = instruction[0]
        number = int(instruction[1:])
        if d == 'R':
            direction = Coords(0, 1)
        elif d == 'L':
            direction = Coords(0, -1)
        elif d == 'U':
            direction = Coords(-1, 0)
        elif d == 'D':
            direction = Coords(1, 0)
        for _ in range(number):
            point += direction
            steps += 1
            points[point] = steps

    return points


def main():
    # lines = get_lines('example.txt')
    # lines = get_lines('example2.txt')
    lines = get_lines('input.txt')

    wire1 = lines[0].split(',')
    wire2 = lines[1].split(',')

    points1 = get_points(wire1)
    points2 = get_points(wire2)

    common_points = set(points1.keys()) & set(points2.keys())

    min_distance = inf
    for coords in common_points:
        min_distance = min(min_distance, points1[coords] + points2[coords])
    print(min_distance)


if __name__ == '__main__':
    print()
    main()
