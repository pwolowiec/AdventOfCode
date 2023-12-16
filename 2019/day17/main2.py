from my_tools import *
from intcode17 import Intcode


def main():
    intcode = Intcode('input3.txt')

    m = 'A,B,A,C,A,A,C,B,C,B\n'
    a = 'L,12,L,8,R,12\n'
    b = 'L,10,L,8,L,12,R,12\n'
    c = 'R,12,L,8,L,10\n'
    d = 'n\n'

    mm = list(map(ord, m))
    aa = list(map(ord, a))
    bb = list(map(ord, b))
    cc = list(map(ord, c))
    dd = list(map(ord, d))

    runner = intcode.run()
    data = next(runner)

    for char in mm:
        intcode.input_value(char)
        next(runner)
    for char in aa:
        intcode.input_value(char)
        next(runner)
    for char in bb:
        intcode.input_value(char)
        next(runner)
    for char in cc:
        intcode.input_value(char)
        next(runner)
    for char in dd:
        intcode.input_value(char)
        data = next(runner)

    print(data[-1])

    # while len(queue) > 0:
    #     coords, neighbour = queue.pop(0)
    #
    #     for step in get_to[coords]:
    #         intcode.input_value(directions[step])
    #         next(runner)
    #
    #     intcode.input_value(directions[neighbour])
    #     tile = next(runner)[0]
    #
    #     new_coords = coords + neighbour
    #     grid.add(new_coords, tile_dict[tile])
    #     if tile != 0:
    #         intcode.input_value(directions[-neighbour])
    #         next(runner)
    #
    #         get_to[new_coords] = get_to[coords] + [neighbour]
    #         get_back[new_coords] = [-neighbour] + get_back[coords]
    #         for new_neighbour in Coords.four_neighbour_directions():
    #             if new_coords + new_neighbour not in grid.grid:
    #                 queue.append((new_coords, new_neighbour))
    #
    #     for step in get_back[coords]:
    #         intcode.input_value(directions[step])
    #         next(runner)
    #
    #     print(grid)


if __name__ == '__main__':
    print()
    main()
