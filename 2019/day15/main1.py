from my_tools import *
from intcode15 import Intcode


def main():
    intcode = Intcode('input.txt')

    grid = AdaptiveGrid('#')

    directions = {
        Coords(-1, 0): 1,
        Coords(1, 0): 2,
        Coords(0, -1): 3,
        Coords(0, 1): 4,
    }
    tile_dict = {
        0: '#',
        1: '.',
        2: 'E',
    }

    start = Coords(0, 0)
    grid.add(start, 'S')
    get_to = {start: []}
    get_back = {start: []}
    queue = [(start, neighbour) for neighbour in Coords.four_neighbour_directions()]

    runner = intcode.run()
    intcode.input_value(3)
    next(runner)

    while len(queue) > 0:
        coords, neighbour = queue.pop(0)

        for step in get_to[coords]:
            intcode.input_value(directions[step])
            next(runner)

        intcode.input_value(directions[neighbour])
        tile = next(runner)[0]

        new_coords = coords + neighbour
        grid.add(new_coords, tile_dict[tile])
        if tile != 0:
            intcode.input_value(directions[-neighbour])
            next(runner)

            get_to[new_coords] = get_to[coords] + [neighbour]
            get_back[new_coords] = [-neighbour] + get_back[coords]
            for new_neighbour in Coords.four_neighbour_directions():
                if new_coords + new_neighbour not in grid.grid:
                    queue.append((new_coords, new_neighbour))

        for step in get_back[coords]:
            intcode.input_value(directions[step])
            next(runner)

        print(grid)


if __name__ == '__main__':
    print()
    main()
