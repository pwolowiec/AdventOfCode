from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')
    line = lines[0]

    steps = line.split(', ')
    instructions = []
    for step in steps:
        instructions.append((step[0], int(step[1:])))

    print(part1(instructions))
    print(part2(instructions))


def part1(instructions):
    position = Coords(0, 0)
    direction = Coords.from_arrow('^')
    for turn, distance in instructions:
        if turn == 'L':
            direction = direction.rotated_counterclockwise()
        else:
            direction = direction.rotated_clockwise()
        position += direction * distance
    return abs(position.x) + abs(position.y)


def part2(instructions):
    position = Coords(0, 0)
    direction = Coords.from_arrow('^')

    visited = {position}
    for turn, distance in instructions:
        if turn == 'L':
            direction = direction.rotated_counterclockwise()
        else:
            direction = direction.rotated_clockwise()
        for i in range(distance):
            position += direction
            if position in visited:
                return abs(position.x) + abs(position.y)
            visited.add(position)


if __name__ == '__main__':
    print()
    main()
