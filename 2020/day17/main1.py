from my_tools import *


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    no_of_turns = 6

    coords = set()
    for y, line in enumerate(lines):
        for z, value in enumerate(line):
            if value == '#':
                coords.add(Coords3(0, y, z))

    for _ in range(no_of_turns):
        all_possible_coords = set()
        for c in coords:
            for n in c.neighbours_26():
                all_possible_coords.add(n)

        new_coords = set()
        for c in all_possible_coords:
            count = 0
            for n in c.neighbours_26():
                if n in coords:
                    count += 1
            if count == 3 or count == 2 and c in coords:
                new_coords.add(c)

        coords = new_coords

    print(len(coords))


if __name__ == '__main__':
    print()
    main()
