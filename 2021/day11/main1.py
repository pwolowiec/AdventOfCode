from collections import namedtuple

CoordsBase = namedtuple('CoordsBase', ['y', 'x'])


class Coords(CoordsBase):
    def __add__(self, other):
        return Coords(self.y + other.end_y, self.x + other.end_x)


def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')
    steps = 100

    neighbors = [Coords(-1, -1),
                 Coords(-1, 0),
                 Coords(-1, 1),
                 Coords(0, -1),
                 Coords(0, 1),
                 Coords(1, -1),
                 Coords(1, 0),
                 Coords(1, 1)]

    energy = [[int(c) for c in line] for line in lines]

    for row in energy:
        print(''.join([str(x) for x in row]))
    print()

    flashes = 0
    for _ in range(steps):
        queue = []
        for y in range(10):
            for x in range(10):
                energy[y][x] += 1
                if energy[y][x] == 10:
                    queue.append(Coords(y, x))

        while len(queue) > 0:
            c = queue.pop(0)
            flashes += 1
            for n in neighbors:
                cc = c + n
                if 0 <= cc.y < 10 and 0 <= cc.x < 10:
                    energy[cc.y][cc.x] += 1
                    if energy[cc.y][cc.x] == 10:
                        queue.append(Coords(cc.y, cc.x))

        for y in range(10):
            for x in range(10):
                if energy[y][x] > 9:
                    energy[y][x] = 0

    for row in energy:
        print(''.join([str(x) for x in row]))
    print()

    print(flashes)


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
