from collections import namedtuple

Coords = namedtuple('Coords', ['x', 'y', 'z'])


def main():
    lines = get_input('example.txt')
    # lines = get_input('input.txt')

    neighbors = [Coords(-1, 0, 0),
                 Coords(1, 0, 0),
                 Coords(0, -1, 0),
                 Coords(0, 1, 0),
                 Coords(0, 0, -1),
                 Coords(0, 0, 1)]

    coords = set()
    for line in lines:
        [x, y, z] = line.split(',')
        coords.add(Coords(int(x), int(y), int(z)))

    count = 0
    for c in coords:
        for n in neighbors:
            if Coords(c.x + n.x, c.y + n.y, c.z + n.z) not in coords:
                count += 1

    print(count)
    print()


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
