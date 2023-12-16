from my_tools import *


def main():
    # lines = get_input('example.txt')
    lines = get_lines('example2.txt')  # 590784
    # lines = get_input('example3.txt')
    # lines = get_input('input.txt')

    on = set()
    for line in lines:
        onoff, coords1, coords2 = process_line(line)
        if onoff:
            for x in range(-50, 51):
                for y in range(-50, 51):
                    for z in range(-50, 51):
                        coords = Coords3(x, y, z)
                        if coords1 <= coords <= coords2:
                            on.add(coords)
        else:
            new_on = set()
            for coords in on:
                if not (coords1 <= coords <= coords2):
                    new_on.add(coords)
            on = new_on

        print(onoff, coords1, coords2)

    print()
    print(len(on))


def process_line(line):
    onoff, line = line.split()
    x, y, z = line.split(',')
    x1, x2 = map(int, x[2:].split('..'))
    y1, y2 = map(int, y[2:].split('..'))
    z1, z2 = map(int, z[2:].split('..'))
    return int(onoff == 'on'), Coords3(x1, y1, z1), Coords3(x2, y2, z2)


if __name__ == '__main__':
    print()
    main()
