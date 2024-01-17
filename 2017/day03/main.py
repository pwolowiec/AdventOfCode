from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    for line in lines:
        print(part1(int(line)))
        print(part2(int(line)))


def part1(number):
    if number == 1:
        return 0
    r, r_max = get_ring(number)
    a = (r_max - number) % (2 * r)
    return r + abs(r - a)


def get_ring(number):
    corner = 1
    for i in integers_from(0):
        corner += 8 * i
        if corner >= number:
            return i, corner


def part2(number):
    grid = AdaptiveGrid(0)
    coords = Coords(0, 0)
    direction = Coords(0, 1)

    grid.set(coords, 1)

    while True:
        coords += direction
        if grid.get(coords + direction.rotated_counterclockwise()) == 0:
            direction = direction.rotated_counterclockwise()

        value = 0
        for neighbour in coords.eight_neighbours():
            value += grid.get(neighbour)
        grid.set(coords, value)
        if value > number:
            return value


if __name__ == '__main__':
    print()
    main()
