from my_tools import *


# directions around F on keyboard: G V C D R T

def get_coords(line):
    neighbours_dict = {
        'g': Coords(0, 1),
        'v': Coords(1, 0),
        'c': Coords(1, -1),
        'd': Coords(0, -1),
        'r': Coords(-1, 0),
        't': Coords(-1, 1)
    }

    line = line \
        .replace('se', 'v') \
        .replace('sw', 'c') \
        .replace('ne', 't') \
        .replace('nw', 'r') \
        .replace('e', 'g') \
        .replace('w', 'd')

    coords = Coords(0, 0)
    for c in line:
        coords += neighbours_dict[c]

    return coords


def life(tiles):
    neighbours = (
        Coords(0, 1),
        Coords(1, 0),
        Coords(1, -1),
        Coords(0, -1),
        Coords(-1, 0),
        Coords(-1, 1)
    )

    all_candidates = set()
    for tile in tiles:
        all_candidates.add(tile)
        for neighbour in neighbours:
            all_candidates.add(tile + neighbour)

    new_tiles = set()
    for candidate in all_candidates:
        count = 0
        for neighbour in neighbours:
            if candidate + neighbour in tiles:
                count += 1
        if candidate in tiles and 1 <= count <= 2:
            new_tiles.add(candidate)
        if candidate not in tiles and count == 2:
            new_tiles.add(candidate)

    return new_tiles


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

    for _ in range(100):
        black_tiles = life(black_tiles)

    print()
    print(len(black_tiles))


if __name__ == '__main__':
    print()
    main()
