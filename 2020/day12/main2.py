from my_tools import *


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    position = Coords(0, 0)
    waypoint = Coords(-1, 10)
    directions = Coords.four_neighbour_directions()

    for line in lines:
        instruction, value = line[0], int(line[1:])
        if instruction == 'N':
            waypoint += directions[0] * value
        elif instruction == 'E':
            waypoint += directions[1] * value
        elif instruction == 'S':
            waypoint += directions[2] * value
        elif instruction == 'W':
            waypoint += directions[3] * value
        elif instruction == 'R':
            for _ in range(value // 90):
                waypoint = waypoint.rotated_clockwise()
        elif instruction == 'L':
            for _ in range(value // 90 * 3):
                waypoint = waypoint.rotated_clockwise()
        elif instruction == 'F':
            position += waypoint * value

    print()
    print(position)
    print(abs(position.y) + abs(position.x))


if __name__ == '__main__':
    print()
    main()
