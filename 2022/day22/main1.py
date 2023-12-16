def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    instructions = lines[-1]
    map = lines[:-2]

    height = len(map)
    width = max([len(row) for row in map])

    for y in range(height):
        map[y] = '_' + map[y].replace(' ', '_').ljust(width, '_') + '_'

    empty_row = ['_' * (width + 2)]
    map = empty_row + map + empty_row

    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

    instructions = instructions.replace('L', ' L ').replace('R', ' R ').replace('  ', ' ').split(' ')

    y = 1
    x = map[y].find('.')
    direction_index = 0

    for instruction in instructions:
        if instruction == 'R':
            direction_index += 1
            direction_index %= 4
        elif instruction == 'L':
            direction_index -= 1
            direction_index %= 4
        else:
            direction = directions[direction_index]
            for _ in range(int(instruction)):
                yy = y + direction[0]
                xx = x + direction[1]
                while map[yy][xx] == '_':
                    yy += direction[0]
                    xx += direction[1]
                    yy %= (height + 2)
                    xx %= (width + 2)

                if map[yy][xx] == '#':
                    break
                elif map[yy][xx] == '.':
                    y = yy
                    x = xx

    print(y, x, direction_index)
    print(y * 1000 + x * 4 + direction_index)

def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
