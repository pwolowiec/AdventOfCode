from my_tools import *


def life(tiles):
    all_candidates = set()
    for y in range(5):
        for x in range(5):
            all_candidates.add(Coords(y, x))

    new_tiles = set()
    for candidate in all_candidates:
        count = 0
        for neighbour in Coords.four_neighbour_directions():
            if candidate + neighbour in tiles:
                count += 1
        if candidate in tiles and count == 1:
            new_tiles.add(candidate)
        if candidate not in tiles and 1 <= count <= 2:
            new_tiles.add(candidate)

    return new_tiles


def encode(black_tiles):
    value = 0
    exponent = 0
    for y in range(5):
        for x in range(5):
            if Coords(y, x) in black_tiles:
                value += pow(2, exponent)
            exponent += 1
    return value


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    grid = OldGrid(lines)
    black_tiles = {coords for coords in grid.grid if grid.grid[coords] == '#'}

    codes = {encode(black_tiles)}

    while True:
        # grid = AdaptiveGrid('.')
        # for tile in black_tiles:
        #     grid.add(tile, '#')
        # print(grid)

        black_tiles = life(black_tiles)
        code = encode(black_tiles)
        if code in codes:
            print(code)
            break
        codes.add(code)


if __name__ == '__main__':
    print()
    main()
