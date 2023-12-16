from collections import namedtuple

Coords = namedtuple('Coords', ['y', 'x'])


def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    directions = lines[0]
    no_of_rocks = 2022

    rock_coords = [
        [Coords(0, 2), Coords(0, 3), Coords(0, 4), Coords(0, 5)],
        [Coords(0, 3), Coords(1, 2), Coords(1, 3), Coords(1, 4), Coords(2, 3)],
        [Coords(0, 2), Coords(0, 3), Coords(0, 4), Coords(1, 4), Coords(2, 4)],
        [Coords(0, 2), Coords(1, 2), Coords(2, 2), Coords(3, 2)],
        [Coords(0, 2), Coords(0, 3), Coords(1, 2), Coords(1, 3)]
    ]

    space_height = 3
    no_of_distinct_rocks = 5
    no_of_directions = len(directions)

    tower = {Coords(0, 0), Coords(0, 1), Coords(0, 2), Coords(0, 3), Coords(0, 4), Coords(0, 5), Coords(0, 6)}

    direction_index = 0
    for rock_index in range(no_of_rocks):
        rock_no = rock_index % no_of_distinct_rocks

        rock = [Coords(c.y + space_height + height(tower), c.x) for c in rock_coords[rock_no]]

        while True:
            # move to the side
            direction = directions[direction_index]
            direction_index = (direction_index + 1) % no_of_directions
            if direction == '>' and can_move_right(rock, tower):
                rock = set([Coords(c.y, c.x + 1) for c in rock])
            if direction == '<' and can_move_left(rock, tower):
                rock = set([Coords(c.y, c.x - 1) for c in rock])

            # move down
            if can_move_down(rock, tower):
                rock = set([Coords(c.y - 1, c.x) for c in rock])
            else:
                tower = tower.union(rock)
                break

        # print_tower(tower)

    print()
    print(height(tower) - 1)


def can_move_right(rock, tower):
    if rock_right(rock) >= 6:
        return False
    for c in rock:
        if Coords(c.end_y, c.end_x + 1) in tower:
            return False
    return True


def can_move_left(rock, tower):
    if rock_left(rock) <= 0:
        return False
    for c in rock:
        if Coords(c.end_y, c.end_x - 1) in tower:
            return False
    return True


def can_move_down(rock, tower):
    for c in rock:
        if Coords(c.end_y - 1, c.end_x) in tower:
            return False
    return True


def print_tower(tower):
    tower_width = 7
    tower_height = height(tower)

    for y in range(tower_height - 1, -1, -1):
        row = '{0:3}  '.format(y)
        for x in range(tower_width):
            if Coords(y, x) in tower:
                row += '#'
            else:
                row += '.'

        print(row)
    print()


def rock_right(rock):
    return max([c.end_x for c in rock])


def rock_left(rock):
    return min([c.end_x for c in rock])


def height(tower):
    if len(tower) == 0:
        return 0
    return max([c.end_y for c in tower]) + 1


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
