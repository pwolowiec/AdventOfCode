from collections import namedtuple

CoordsBase = namedtuple('CoordsBase', ['y', 'x'])


class Coords(CoordsBase):
    def __add__(self, other):
        return Coords(self.y + other.end_y, self.x + other.end_x)


def main():
    # lines = get_input('mini_example.txt')
    lines = get_input('example.txt')
    # lines = get_input('input.txt')

    rounds = 10
    all_neighbors = [Coords(-1, -1),
                     Coords(-1, 0),
                     Coords(-1, 1),
                     Coords(0, -1),
                     Coords(0, 1),
                     Coords(1, -1),
                     Coords(1, 0),
                     Coords(1, 1)]
    directions = [Coords(-1, 0),
                  Coords(1, 0),
                  Coords(0, -1),
                  Coords(0, 1)]
    neighbors = {Coords(-1, 0): [Coords(-1, -1), Coords(-1, 0), Coords(-1, 1)],
                 Coords(1, 0): [Coords(1, -1), Coords(1, 0), Coords(1, 1)],
                 Coords(0, -1): [Coords(-1, -1), Coords(0, -1), Coords(1, -1)],
                 Coords(0, 1): [Coords(-1, 1), Coords(0, 1), Coords(1, 1)]}
    directions_len = len(directions)

    elf_positions = set()
    for y in range(len(lines)):
        for x in range(len(lines[0])):
            if lines[y][x] == '#':
                elf_positions.add(Coords(y, x))

    for round in range(rounds):
        print(round)
        for y in range(min(elf.y for elf in elf_positions), max(elf.y for elf in elf_positions) + 1):
            s = ''
            for x in range(min(elf.x for elf in elf_positions), max(elf.x for elf in elf_positions) + 1):
                if Coords(y, x) in elf_positions:
                    s += '#'
                else:
                    s += '.'
            print(s)
        print()

        desired_positions = dict()
        for position in elf_positions:
            desired_positions[position] = position
            if len(set([n + position for n in all_neighbors]).intersection(elf_positions)) != 0:
                for i in range(directions_len):
                    preferred_direction_index = (round + i) % directions_len
                    preferred_direction = directions[preferred_direction_index]
                    if len(set([position + n for n in neighbors[preferred_direction]]).intersection(elf_positions)) == 0:
                        desired_positions[position] = position + preferred_direction
                        break

        new_positions = dict()
        for elf in elf_positions:
            new_positions[elf] = desired_positions[elf]
            for other_elf in elf_positions:
                if elf != other_elf:
                    if desired_positions[elf] == desired_positions[other_elf]:
                        new_positions[elf] = elf

        elf_positions = new_positions.values()

    print(rounds)
    for y in range(min(elf.y for elf in elf_positions), max(elf.y for elf in elf_positions) + 1):
        s = ''
        for x in range(min(elf.x for elf in elf_positions), max(elf.x for elf in elf_positions) + 1):
            if Coords(y, x) in elf_positions:
                s += '#'
            else:
                s += '.'
        print(s)
    print()

    size = Coords(max(elf.y for elf in elf_positions) - min(elf.y for elf in elf_positions) + 1,
                  max(elf.x for elf in elf_positions) - min(elf.x for elf in elf_positions) + 1)

    print(size.y, size.x, len(elf_positions))
    print(size.y * size.x - len(elf_positions))
    print()


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
