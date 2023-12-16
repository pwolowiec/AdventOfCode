from my_tools import *


class IntervalTree:
    def __init__(self, corner, size):
        print(size, corner)

        self.lower_corner = corner
        self.upper_corner = corner + Coords3(size, size, size) - Coords3(1, 1, 1)
        self.size = size
        self.children = []
        self.value = 0

    def get_value(self):
        if self.children:
            return sum(map(lambda c: c.get_value(), self.children))
        else:
            return self.value * pow(self.size, 3)

    def set_value(self, value, coords1, coords2):
        if coords1 <= self.lower_corner and self.upper_corner <= coords2:
            self.children = []
            self.value = value
        elif self.upper_corner.any_less_than(coords1) or coords2.any_less_than(self.lower_corner):
            return
        else:
            if not self.children:
                self.init_children()
            for c in self.children:
                c.set_value(value, coords1, coords2)

    def init_children(self):
        child_size = self.size // 2
        self.children = [IntervalTree(self.lower_corner + (Coords3(0, 0, 0) * child_size), child_size),
                         IntervalTree(self.lower_corner + (Coords3(0, 0, 1) * child_size), child_size),
                         IntervalTree(self.lower_corner + (Coords3(0, 1, 0) * child_size), child_size),
                         IntervalTree(self.lower_corner + (Coords3(0, 1, 1) * child_size), child_size),
                         IntervalTree(self.lower_corner + (Coords3(1, 0, 0) * child_size), child_size),
                         IntervalTree(self.lower_corner + (Coords3(1, 0, 1) * child_size), child_size),
                         IntervalTree(self.lower_corner + (Coords3(1, 1, 0) * child_size), child_size),
                         IntervalTree(self.lower_corner + (Coords3(1, 1, 1) * child_size), child_size)]


def main():
    # lines = get_input('example2.txt')
    # lines = get_input('example3.txt')
    lines = get_lines('input.txt')

    # tree = IntervalTree(Coords3(0, 0, 0), size)

    numbers_x, numbers_y, numbers_z = get_numbers(lines)

    # print(numbers_x)
    # print(numbers_y)
    # print(numbers_z)
    # print()

    on = set()
    for i, line in enumerate(lines):
        print(f'*** {i + 1:2} out of {len(lines)} ***')
        onoff, coords1, coords2 = extract_data_from_line(line)
        tmp = coords2 + Coords3(1, 1, 1)

        ix = numbers_x.index(coords1.x)
        iy = numbers_y.index(coords1.y)
        iz = numbers_z.index(coords1.z)

        jx = numbers_x.index(tmp.x)
        jy = numbers_y.index(tmp.y)
        jz = numbers_z.index(tmp.z)

        # print(onoff, '  ', *coords1, '  ', *coords2)
        if onoff:
            for x in numbers_x[ix:jx]:
                for y in numbers_y[iy:jy]:
                    for z in numbers_z[iz:jz]:
                        on.add(Coords3(x, y, z))
        else:
            new_on = set()
            for coords in on:
                if not (coords1 <= coords <= coords2):
                    new_on.add(coords)
            on = new_on

        # ooo = list(on)
        # ooo.sort()
        # print()
        # for o in ooo:
        #     print(*o)
        # print()

    count = 0
    for x, next_x in zip(numbers_x[:-1], numbers_x[1:]):
        for y, next_y in zip(numbers_y[:-1], numbers_y[1:]):
            for z, next_z in zip(numbers_z[:-1], numbers_z[1:]):
                if Coords3(x, y, z) in on:
                    count += (next_x - x) * (next_y - y) * (next_z - z)

    print()
    print(count)


def get_numbers(lines):
    numbers_x = set()
    numbers_y = set()
    numbers_z = set()
    for i, line in enumerate(lines):
        onoff, coords1, coords2 = extract_data_from_line(line)
        numbers_x.add(coords1.x)
        numbers_x.add(coords2.x + 1)
        numbers_y.add(coords1.y)
        numbers_y.add(coords2.y + 1)
        numbers_z.add(coords1.z)
        numbers_z.add(coords2.z + 1)

    numbers_x = list(numbers_x)
    numbers_y = list(numbers_y)
    numbers_z = list(numbers_z)

    numbers_x.sort()
    numbers_y.sort()
    numbers_z.sort()

    return numbers_x, numbers_y, numbers_z


def extract_data_from_line(line):
    onoff, line = line.split()
    x, y, z = line.split(',')
    x1, x2 = map(int, x[2:].split('..'))
    y1, y2 = map(int, y[2:].split('..'))
    z1, z2 = map(int, z[2:].split('..'))
    return int(onoff == 'on'), Coords3(x1, y1, z1), Coords3(x2, y2, z2)


if __name__ == '__main__':
    print()
    main()
