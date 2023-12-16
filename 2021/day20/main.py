from my_tools import *


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')  # 5177 < answer

    # steps = 2
    steps = 50

    next_step_dict = lines[0]
    lines = lines[2:]

    total_height = len(lines) + 2 * steps
    total_width = len(lines[0]) + 2 * steps

    points = set()
    for y, line in enumerate(lines):
        for x, item in enumerate(line):
            if item == '#':
                points.add(Coords(steps + y, steps + x))

    for step in range(steps):
        is_odd_step = bool(step % 2 == 1)
        new_points = set()
        for y in range(total_height):
            for x in range(total_width):
                coords = Coords(y, x)
                index_str = ''
                for n in coords.nine_neighbours():
                    if bool(n in points) ^ is_odd_step:
                        index_str += '1'
                    else:
                        index_str += '0'
                index = int(index_str, 2)
                if bool(next_step_dict[index] == '.') ^ is_odd_step:
                    new_points.add(coords)
        points = new_points

    print()
    print(len(points))


def print_points(points, total_height, total_width):
    print()
    for y in range(total_height):
        s = ''
        for x in range(total_width):
            s += '#' if Coords(y, x) in points else '.'
        print(s)


if __name__ == '__main__':
    print()
    main()
