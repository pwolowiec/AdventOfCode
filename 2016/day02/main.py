from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    print(part1(lines))
    print(part2(lines))


def part1(lines):
    grid = OldGrid(["123",
                 "456",
                 "789"])
    grid.add_border(' ')
    position = Coords(1, 1)
    code = ''
    for line in lines:
        for char in line:
            new_position = position + Coords.from_ULDR(char)
            if grid.value(new_position) != ' ':
                position = new_position
        code += grid.value(position)
    return code


def part2(lines):
    grid = OldGrid(["  1  ",
                 " 234 ",
                 "56789",
                 " ABC ",
                 "  D  "])
    grid.add_border(' ')
    position = Coords(2, 0)
    code = ''
    for line in lines:
        for char in line:
            new_position = position + Coords.from_ULDR(char)
            if grid.value(new_position) != ' ':
                position = new_position
        code += grid.value(position)
    return code


if __name__ == '__main__':
    print()
    main()
