from my_tools import *


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    position = Coords(0, 0)
    directions = Coords.four_neighbour_directions()
    direction_index = 1

    for line in lines:
        instruction, value = line[0], int(line[1:])
        if instruction == 'N':
            position += directions[0] * value
        elif instruction == 'E':
            position += directions[1] * value
        elif instruction == 'S':
            position += directions[2] * value
        elif instruction == 'W':
            position += directions[3] * value
        elif instruction == 'F':
            position += directions[direction_index] * value
        elif instruction == 'R':
            direction_index += value // 90
            direction_index %= 4
        elif instruction == 'L':
            direction_index -= value // 90
            direction_index %= 4

    print(position)
    print(abs(position.y) + abs(position.x))


if __name__ == '__main__':
    print()
    main()
