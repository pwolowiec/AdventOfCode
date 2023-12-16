import numpy as np


def main():
    # lines, size = get_input('example.txt'), 10
    lines, size = get_input('input.txt'), 1000

    # for line in lines:
    #     print(line)
    # print()
    # print()

    values = [[0 for x in range(size)] for y in range(size)]

    for line in lines:
        coords = line.split(' -> ')
        coords0 = coords[0].split(',')
        coords1 = coords[1].split(',')
        x0, y0, x1, y1 = int(coords0[0]), int(coords0[1]), int(coords1[0]), int(coords1[1])

        if x0 == x1:
            s = np.sign(y1 - y0)
            for y in range(y0, y1 + s, s):
                values[y][x0] += 1
        elif y0 == y1:
            s = np.sign(x1 - x0)
            for x in range(x0, x1 + s, s):
                values[y0][x] += 1
        else:
            xs = np.sign(x1 - x0)
            ys = np.sign(y1 - y0)

            d = np.abs(x1 - x0)

            for i in range(d+1):
                values[y0 + i * ys][x0 + i * xs] += 1

    count = 0
    for y in range(size):
        for x in range(size):
            if values[y][x] > 1:
                count += 1

    # for row in values:
    #     print(row)
    print(count)


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
