from collections import namedtuple

CoordsBase = namedtuple('CoordsBase', ['y', 'x'])


class Coords(CoordsBase):
    def __add__(self, other):
        return Coords(self.y + other.end_y, self.x + other.end_x)

    def __mul__(self, other: int):
        return Coords(self.y * other, self.x * other)

    def __mod__(self, other: int):
        return Coords(self.y % other, self.x % other)


def main():
    example_map = [
        '  a ',
        'bcd ',
        '  ef'
    ]
    input_map = [
        ' ab',
        ' c ',
        'de ',
        'f  '
    ]

    # example
    neighbors_example = dict()
    neighbors_example[('a', '>')] = ('f', '<')
    neighbors_example[('a', '^')] = ('b', 'v')
    neighbors_example[('a', '<')] = ('c', 'v')
    neighbors_example[('a', 'v')] = ('d', 'v')
    neighbors_example[('b', '>')] = ('c', '>')
    neighbors_example[('b', '^')] = ('a', 'v')
    neighbors_example[('b', '<')] = ('f', '^')
    neighbors_example[('b', 'v')] = ('e', '^')
    neighbors_example[('c', '>')] = ('d', '>')
    neighbors_example[('c', '^')] = ('a', '>')
    neighbors_example[('c', '<')] = ('b', '<')
    neighbors_example[('c', 'v')] = ('e', '>')
    neighbors_example[('d', '>')] = ('f', 'v')
    neighbors_example[('d', '^')] = ('a', '^')
    neighbors_example[('d', '<')] = ('c', '<')
    neighbors_example[('d', 'v')] = ('e', 'v')
    neighbors_example[('e', '>')] = ('f', '>')
    neighbors_example[('e', '^')] = ('d', '^')
    neighbors_example[('e', '<')] = ('c', '^')
    neighbors_example[('e', 'v')] = ('b', '^')
    neighbors_example[('f', '>')] = ('a', '<')
    neighbors_example[('f', '^')] = ('d', '<')
    neighbors_example[('f', '<')] = ('e', '<')
    neighbors_example[('f', 'v')] = ('b', '>')

    # input
    neighbors_input = dict()
    neighbors_input[('a', '>')] = ('b', '>')
    neighbors_input[('a', '^')] = ('f', '>')
    neighbors_input[('a', '<')] = ('d', '>')
    neighbors_input[('a', 'v')] = ('c', 'v')
    neighbors_input[('b', '>')] = ('e', '<')
    neighbors_input[('b', '^')] = ('f', '^')
    neighbors_input[('b', '<')] = ('a', '<')
    neighbors_input[('b', 'v')] = ('c', '<')
    neighbors_input[('c', '>')] = ('b', '^')
    neighbors_input[('c', '^')] = ('a', '^')
    neighbors_input[('c', '<')] = ('d', 'v')
    neighbors_input[('c', 'v')] = ('e', 'v')
    neighbors_input[('d', '>')] = ('e', '>')
    neighbors_input[('d', '^')] = ('c', '>')
    neighbors_input[('d', '<')] = ('a', '>')
    neighbors_input[('d', 'v')] = ('f', 'v')
    neighbors_input[('e', '>')] = ('b', '<')
    neighbors_input[('e', '^')] = ('c', '^')
    neighbors_input[('e', '<')] = ('d', '<')
    neighbors_input[('e', 'v')] = ('f', '<')
    neighbors_input[('f', '>')] = ('e', '^')
    neighbors_input[('f', '^')] = ('d', '^')
    neighbors_input[('f', '<')] = ('a', 'v')
    neighbors_input[('f', 'v')] = ('b', 'v')

    #                           >             v             <               ^
    direction_coords = [Coords(0, 1), Coords(1, 0), Coords(0, -1), Coords(-1, 0)]
    direction_symbols = ['>', 'v', '<', '^']
    direction_len = len(direction_symbols)
    direction_indices = dict(zip(direction_symbols, range(direction_len)))

    lines, size, meta_map, neighbors = get_input('example.txt'), 4, example_map, neighbors_example
    # lines, size, meta_map, neighbors = get_input('input.txt'), 50, input_map, neighbors_input

    instructions = lines[-1].replace('L', ' L ').replace('R', ' R ').replace('  ', ' ').split(' ')

    map = dict()
    for meta_y in range(len(meta_map)):
        for meta_x in range(len(meta_map[0])):
            if meta_map[meta_y][meta_x] != ' ':
                room = []
                for rest_y in range(size):
                    y = meta_y * size + rest_y
                    x = meta_x * size
                    row = lines[y][x:x + size]
                    room.append(row)
                map[meta_map[meta_y][meta_x]] = room

    for line in meta_map:
        print(line)
    print()

    for line in lines[:-2]:
        print(line)
    print()

    map_index = 'a'
    coords = Coords(0, 0)
    direction_index = 0

    for instruction in instructions:
        direction_symbol = direction_symbols[direction_index]

        print(map_index, coords.y, coords.x, direction_symbol, ' ', instruction)

        if instruction == 'R':
            direction_index += 1
            direction_index %= direction_len
        elif instruction == 'L':
            direction_index -= 1
            direction_index %= direction_len
        else:
            instruction = int(instruction)
            for i in range(instruction):
                new_map_index = map_index
                new_coords = coords + direction_coords[direction_index]
                new_direction_index = direction_index

                if not (0 <= new_coords.y < size and 0 <= new_coords.x < size):
                    (new_map_index, new_direction_symbol) = neighbors[(map_index, direction_symbol)]
                    new_direction_index = direction_indices[new_direction_symbol]

                    new_coords %= size
                    for _ in range(direction_index, new_direction_index + direction_len):
                        new_coords = Coords(new_coords.x, size - 1 - new_coords.y)

                if map[new_map_index][new_coords.y][new_coords.x] == '#':
                    break
                else:
                    map_index = new_map_index
                    coords = new_coords
                    direction_index = new_direction_index

    print(map_index, coords.y, coords.x, direction_symbols[direction_index])

    for meta_y in range(len(meta_map)):
        for meta_x in range(len(meta_map[0])):
            if meta_map[meta_y][meta_x] == map_index:
                coords += Coords(meta_y * size + 1, meta_y * size + 1)

    print()
    print(coords.y, coords.x, direction_index)
    print(coords.y * 1000 + coords.x * 4 + direction_index)


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
