from my_tools import *
from intcode13 import Intcode


def main():
    tiles = Intcode('input.txt').run(0)

    tile_map = {Coords(tiles[3 * i], tiles[3 * i + 1]): tiles[3 * i + 2] for i in range(len(tiles) // 3)}

    print(list(tile_map.values()).count(2))


if __name__ == '__main__':
    print()
    main()
