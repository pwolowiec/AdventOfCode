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
    coord = text.has_split(',')
    return int(coord[0]), int(coord[1])


def count_sand(sand, source_x, source_y, limit):
    count = 0
    while True:
        x, y = source_x, source_y
        while True:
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
        if y == source_y:
            return count

        # for i in range(len(sand)):
        #     print(''.join(sand[i][480:520]))
        # print()


def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    source_x, source_y = 500, 0

    w = 1000
    h = 1000

    sand = [['.'] * w for _ in range(h)]
    sand[source_y][source_x] = 'x'

    for line in lines:
        directions = line.split(' -> ')

        biggest_y = 0
        x, y = get_coords(directions[0])
        for i, direction in enumerate(directions):
            new_x, new_y = get_coords(direction)
            biggest_y = max(biggest_y, new_y)
            delta_x, delta_y = sign(new_x - x), sign(new_y - y)
            while x != new_x or y != new_y:
                sand[y][x] = '#'
                x += delta_x
                y += delta_y
            sand[y][x] = '#'

    for i in range(w):
        sand[biggest_y + 2][i] = '#'

    print(count_sand(sand, source_x, source_y, h-1))


if __name__ == '__main__':
    print()
    main()
