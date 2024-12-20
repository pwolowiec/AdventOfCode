from my_tools import *


def life(tiles, neighbours):
    all_candidates = set()
    for tile in tiles:
        all_candidates.add(tile)
        (l, y, x) = tile
        for neighbour in neighbours[Coords(y, x)]:
            (nl, ny, nx) = neighbour
            neighbour = (l + nl, ny, nx)
            all_candidates.add(neighbour)

    new_tiles = set()
    for candidate in all_candidates:
        (l, y, x) = candidate
        count = 0
        for neighbour in neighbours[Coords(y, x)]:
            (nl, ny, nx) = neighbour
            neighbour = (l + nl, ny, nx)
            if neighbour in tiles:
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

    # time = 10
    time = 200

    simple_neighbours = dict()
    for y in range(5):
        for x in range(5):
            if y == 2 and x == 2:
                continue
            coords = Coords(y, x)
            simple_neighbours[coords] = coords.four_neighbours()
    neighbours = dict()
    for coords, ns in simple_neighbours.items():
        x = []
        for n in ns:
            if n.y == -1:
                x.append((-1, 1, 2))
            elif n.y == 5:
                x.append((-1, 3, 2))
            elif n.x == -1:
                x.append((-1, 2, 1))
            elif n.x == 5:
                x.append((-1, 2, 3))
            elif n.x == 2 and n.y == 2:
                if coords.y == 1:
                    for i in range(5):
                        x.append((1, 0, i))
                elif coords.y == 3:
                    for i in range(5):
                        x.append((1, 4, i))
                elif coords.x == 1:
                    for i in range(5):
                        x.append((1, i, 0))
                elif coords.x == 3:
                    for i in range(5):
                        x.append((1, i, 4))
            else:
                x.append((0, n.y, n.x))
        neighbours[coords] = x

    grid = OldGrid(lines)
    black_tiles = {(0, coords.y, coords.x) for coords in grid.grid if grid.grid[coords] == '#'}

    for _ in range(time):
        black_tiles = life(black_tiles, neighbours)

    print(len(black_tiles))


if __name__ == '__main__':
    print()
    main()
