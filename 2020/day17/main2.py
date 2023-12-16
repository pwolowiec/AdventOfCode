from my_tools import *
from collections import namedtuple

Coords4Base = namedtuple('Coords4Base', ['x', 'y', 'z', 'w'])


class Coords4(Coords4Base):
    x: int
    y: int
    z: int
    w: int

    def __post_init__(self):
        self.x = int(self.x)
        self.y = int(self.y)
        self.z = int(self.z)
        self.w = int(self.w)

    def __add__(self, other):
        return Coords4(self.x + other.x, self.y + other.y, self.z + other.z, self.w + other.w)

    def neighbours_80(self):
        return list(map(lambda n: self + n, Coords4.neighbour_directions_80()))

    @staticmethod
    def neighbour_directions_80():
        for x in [-1, 0, 1]:
            for y in [-1, 0, 1]:
                for z in [-1, 0, 1]:
                    for w in [-1, 0, 1]:
                        if x or y or z or w:
                            yield Coords4(x, y, z, w)


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    no_of_turns = 6

    coords = set()
    for y, line in enumerate(lines):
        for z, value in enumerate(line):
            if value == '#':
                coords.add(Coords4(0, y, z, 0))

    for _ in range(no_of_turns):
        all_possible_coords = set()
        for c in coords:
            for n in c.neighbours_80():
                all_possible_coords.add(n)

        new_coords = set()
        for c in all_possible_coords:
            count = 0
            for n in c.neighbours_80():
                if n in coords:
                    count += 1
            if count == 3 or count == 2 and c in coords:
                new_coords.add(c)

        coords = new_coords

    print(len(coords))


if __name__ == '__main__':
    print()
    main()
