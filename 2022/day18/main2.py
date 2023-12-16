from collections import namedtuple

CoordsBase = namedtuple('CoordsBase', ['x', 'y', 'z'])


class Coords(CoordsBase):
    def __add__(self, other):
        return Coords(self.x + other.end_x, self.y + other.end_y, self.z + other.z)

    def __sub__(self, other):
        return Coords(self.x - other.end_x, self.y - other.end_y, self.z - other.z)


def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    neighbors = [Coords(-1, 0, 0),
                 Coords(0, -1, 0),
                 Coords(0, 0, -1),
                 Coords(1, 0, 0),
                 Coords(0, 1, 0),
                 Coords(0, 0, 1)]

    coords = set()
    for line in lines:
        [x, y, z] = line.split(',')
        coords.add(Coords(int(x), int(y), int(z)))

    one = Coords(1, 1, 1)
    low = Coords(min([c.x for c in coords]), min([c.y for c in coords]), min([c.z for c in coords])) - one
    high = Coords(max([c.x for c in coords]), max([c.y for c in coords]), max([c.z for c in coords])) + one

    for x in range(low.x, high.x + 1):
        for y in range(low.y, high.y + 1):
            coords.add(Coords(x, y, low.z - 1))
            coords.add(Coords(x, y, high.z + 1))
    for y in range(low.y, high.y + 1):
        for z in range(low.z, high.z + 1):
            coords.add(Coords(low.x - 1, y, z))
            coords.add(Coords(high.x + 1, y, z))
    for z in range(low.z, high.z + 1):
        for x in range(low.x, high.x + 1):
            coords.add(Coords(x, low.y - 1, z))
            coords.add(Coords(x, high.y + 1, z))

    size = high - low + one
    count = -2 * (size.x * size.y + size.y * size.z + size.z * size.x)

    queue = [low]
    visited = {low}
    while len(queue) > 0:
        c = queue.pop(0)
        for n in neighbors:
            cc = c + n
            if cc in coords:
                count += 1
            elif cc not in visited:
                queue.append(cc)
                visited.add(cc)

    print(count)
    print()


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
