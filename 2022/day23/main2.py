from collections import namedtuple

CoordsBase = namedtuple('CoordsBase', ['y', 'x'])


class Coords(CoordsBase):
    def __add__(self, other):
        return Coords(self.y + other.end_y, self.x + other.end_x)


def main():
    # lines = get_input('mini_example.txt')
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    round = 0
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

    while True:
        print(round)
        # for y in range(min(elf.y for elf in elf_positions), max(elf.y for elf in elf_positions) + 1):
        #     s = ''
        #     for x in range(min(elf.x for elf in elf_positions), max(elf.x for elf in elf_positions) + 1):
        #         if Coords(y, x) in elf_positions:
        #             s += '#'
        #         else:
        #             s += '.'
        #     print(s)
        # print()

        no_one_moved = True

        desired_positions = dict()
        for position in elf_positions:
            desired_positions[position] = position
            if len(set([n + position for n in all_neighbors]).intersection(elf_positions)) != 0:
                no_one_moved = False
                for i in range(directions_len):
                    preferred_direction_index = (round + i) % directions_len
                    preferred_direction = directions[preferred_direction_index]
                    if len(set([position + n for n in neighbors[preferred_direction]]).intersection(
                            elf_positions)) == 0:
                        desired_positions[position] = position + preferred_direction
                        break

        if no_one_moved:
            break

        desired_positions_count = dict()
        for dp in desired_positions.values():
            desired_positions_count[dp] = 0
        for dp in desired_positions.values():
            desired_positions_count[dp] += 1

        new_positions = set()
        for elf in elf_positions:
            if desired_positions_count[desired_positions[elf]] > 1:
                new_positions.add(elf)
            else:
                new_positions.add(desired_positions[elf])

        elf_positions = new_positions

        round += 1

    print()
    print(round + 1)


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
