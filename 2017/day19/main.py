from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    width = max(map(len, lines))
    lines = [line.ljust(width, ' ') for line in lines]

    grid = OldGrid(lines)
    grid.add_border(' ')

    coords = grid.find_first('|')
    direction = Coords.south()

    text = ''
    steps = 0
    while True:
        coords += direction
        steps += 1

        value = grid.value(coords)
        if value == ' ':
            break
        elif value.isalpha():
            text += value
        elif value == '+':
            if grid.value(coords + direction.rotated_clockwise()) != ' ':
                direction = direction.rotated_clockwise()
            else:
                direction = direction.rotated_counterclockwise()
    print(text)
    print(steps)


if __name__ == '__main__':
    print()
    main()
