from numpy import sign

from my_tools import *
from intcode13 import Intcode


def main():
    intcode = Intcode('input2.txt')

    tile_map = dict()

    for tiles in intcode.run():

        tile_map |= {Coords(tiles[3 * i], tiles[3 * i + 1]): tiles[3 * i + 2] for i in range(len(tiles) // 3)}

        print(tile_map[Coords(-1, 0)])

        blocks = list(tile_map.values()).count(2)
        ball = None
        paddle = None

        height = 25
        width = 40

        print()
        for y in range(height):
            s = ''
            for x in range(width):
                coords = Coords(x, y)
                if coords not in tile_map:
                    s += ' '
                else:
                    value = tile_map[coords]
                    if value == 0:
                        s += ' '
                    elif value == 1:
                        s += '#'
                    elif value == 2:
                        s += '.'
                    elif value == 3:
                        paddle = coords.y
                        s += '_'
                    elif value == 4:
                        ball = coords.y
                        s += 'o'
            print(s)

        intcode.input_value(sign(ball - paddle))

        if blocks == 0 and ball == 10:
            break


if __name__ == '__main__':
    print()
    main()
