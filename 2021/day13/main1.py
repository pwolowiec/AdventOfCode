from collections import namedtuple

CoordsBase = namedtuple('CoordsBase', ['y', 'x'])


class Coords(CoordsBase):
    def __add__(self, other):
        return Coords(self.y + other.end_y, self.x + other.end_x)


def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    index = [i for i in range(len(lines)) if lines[i] == ''][0]

    coords = set()
    for line in lines[0:index]:
        (x, y) = line.split(',')
        coords.add(Coords(int(y), int(x)))

    instructions = []
    for line in lines[index + 1:]:
        instructions.append((line[11], (int(line[13:]))))

    for instruction in instructions[0:1]:
        for y in range(max(c.y for c in coords) + 1):
            line = ''
            for x in range(max(c.x for c in coords) + 1):
                if Coords(y, x) in coords:
                    line += '#'
                else:
                    line += '.'
            print(line)
        print()

        axis = instruction[0]
        instruction_value = instruction[1]
        new_coords = set()
        for c in coords:
            if axis == 'y' and c.y > instruction_value:
                new_coords.add(Coords(2 * instruction_value - c.y, c.x))
            elif axis == 'x' and c.x > instruction_value:
                new_coords.add(Coords(c.y, 2 * instruction_value - c.x))
            else:
                new_coords.add(c)
        coords = new_coords

    for y in range(max(c.y for c in coords) + 1):
        line = ''
        for x in range(max(c.x for c in coords) + 1):
            if Coords(y, x) in coords:
                line += '#'
            else:
                line += '.'
        print(line)
    print()

    print()
    print(len(coords))


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
