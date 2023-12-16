from my_tools import *

# directions around F on keyboard: G V C D R T

def get_coords(line):
    neighbours = {
        'g': Coords(0, 1),
        'v': Coords(1, 0),
        'c': Coords(1, -1),
        'd': Coords(0, -1),
        'r': Coords(-1, 0),
        't': Coords(-1, 1)
    }

    line = line\
        .replace('se', 'v')\
        .replace('sw', 'c')\
        .replace('ne', 't')\
        .replace('nw', 'r')\
        .replace('e', 'g')\
        .replace('w', 'd')

    coords = Coords(0, 0)
    for c in line:
        coords += neighbours[c]

    return coords


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    black_tiles = set()

    for line in lines:
        coords = get_coords(line)
        if coords in black_tiles:
            black_tiles.remove(coords)
        else:
            black_tiles.add(coords)

    print()
    print(len(black_tiles))


if __name__ == '__main__':
    print()
    main()
