import ast

from numpy import sign


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


def print2d(matrix):
    for row in matrix:
        print(row)
    print()


def get_coords(text):
    coord = text.has_split(', ')
    return int(coord[0][2:]), int(coord[1][2:])


def count_sand(sand, source_x, source_y, limit):
    count = 0
    while True:
        x, y = source_x, source_y
        while True:
            if y == limit:
                return count
            if sand[y+1][x] == '.':
                y += 1
            elif sand[y+1][x - 1] == '.':
                y += 1
                x -= 1
            elif sand[y+1][x + 1] == '.':
                y += 1
                x += 1
            else:
                sand[y][x] = 'o'
                break
        count += 1

        # for i in range(len(sand)):
        #     print(''.join(sand[i][480:520]))
        # print()


def main():
    # lines, special_y = get_input('example.txt'), 10
    lines, special_y = get_input('input.txt'), 2000000

    empty = set()
    beacons = set()

    for line in lines:
        line = line[10:].split(': ')
        line[1] = line[1][21:]
        signal_x, signal_y = get_coords(line[0])
        beacon_x, beacon_y = get_coords(line[1])

        distance = abs(signal_x - beacon_x) + abs(signal_y - beacon_y)

        overlap = distance - abs(signal_y - special_y)
        if overlap >= 0:
            left = signal_x - overlap
            right = signal_x + overlap
            for i in range(left, right+1):
                empty.add(i)

        if beacon_y == special_y:
            beacons.add(beacon_x)

    empty -= beacons

    # print(empty)
    print(len(empty))


if __name__ == '__main__':
    print()
    main()
