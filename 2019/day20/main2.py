from my_tools import *


def find(grid, char):
    for y in range(grid.height):
        for x in range(grid.width):
            coords = Coords(y, x)
            if grid.value(coords) == char:
                return coords


def find_all(grid, char):
    portals = []
    for y in range(grid.height):
        for x in range(grid.width):
            coords = Coords(y, x)
            if grid.value(coords) == char:
                portals.append(coords)
    return portals


def clean_up_grid(grid):
    for coords, char in grid.get_all_items():
        if char == '_':
            char = ' '
        grid.grid[coords] = char + char
    for i in range(grid.width):
        if grid.value(Coords(0, i)) != '  ':
            c1 = grid.value(Coords(0, i))[0]
            c2 = grid.value(Coords(1, i))[0]
            grid.grid[Coords(2, i)] = c1 + c2
    for i in range(grid.width):
        if grid.value(Coords(grid.height - 2, i)) != '  ':
            c1 = grid.value(Coords(grid.height - 2, i))[0]
            c2 = grid.value(Coords(grid.height - 1, i))[0]
            grid.grid[Coords(grid.height - 3, i)] = c1 + c2
    for i in range(grid.height):
        if grid.value(Coords(i, 0)) != '  ':
            c1 = grid.value(Coords(i, 0))[0]
            c2 = grid.value(Coords(i, 1))[0]
            grid.grid[Coords(i, 2)] = c1 + c2
    for i in range(grid.height):
        if grid.value(Coords(i, grid.width - 2)) != '  ':
            c1 = grid.value(Coords(i, grid.width - 2))[0]
            c2 = grid.value(Coords(i, grid.width - 1))[0]
            grid.grid[Coords(i, grid.width - 3)] = c1 + c2
    new_grid = dict()
    for y in range(2, grid.height - 2):
        for x in range(2, grid.width - 2):
            new_grid[Coords(y - 2, x - 2)] = grid.value(Coords(y, x))
    grid.grid = new_grid
    grid.height -= 4
    grid.width -= 4
    space = find(grid, '  ').x
    for i in range(space, grid.width - space):
        if grid.value(Coords(space, i)) != '  ':
            c1 = grid.value(Coords(space, i))[0]
            c2 = grid.value(Coords(space + 1, i))[0]
            grid.grid[Coords(space - 1, i)] = (c1 + c2).lower()
            grid.grid[Coords(space, i)] = '  '
            grid.grid[Coords(space + 1, i)] = '  '
    for i in range(space, grid.width - space):
        if grid.value(Coords(grid.height - 1 - space, i)) != '  ':
            c1 = grid.value(Coords(grid.height - space - 2, i))[0]
            c2 = grid.value(Coords(grid.height - space - 1, i))[0]
            grid.grid[Coords(grid.height - space, i)] = (c1 + c2).lower()
            grid.grid[Coords(grid.height - space - 2, i)] = '  '
            grid.grid[Coords(grid.height - space - 1, i)] = '  '
    for i in range(space, grid.height - space):
        if grid.value(Coords(i, space)) != '  ':
            c1 = grid.value(Coords(i, space))[0]
            c2 = grid.value(Coords(i, space + 1))[0]
            grid.grid[Coords(i, space - 1)] = (c1 + c2).lower()
            grid.grid[Coords(i, space)] = '  '
            grid.grid[Coords(i, space + 1)] = '  '
    for i in range(space, grid.height - space):
        if grid.value(Coords(i, grid.width - 1 - space)) != '  ':
            c1 = grid.value(Coords(i, grid.width - space - 2))[0]
            c2 = grid.value(Coords(i, grid.width - space - 1))[0]
            grid.grid[Coords(i, grid.width - space)] = (c1 + c2).lower()
            grid.grid[Coords(i, grid.width - space - 2)] = '  '
            grid.grid[Coords(i, grid.width - space - 1)] = '  '

    for y in range(grid.height):
        for x in range(grid.width):
            coords = Coords(y, x)
            if grid.value(coords) == '  ':
                grid.grid[coords] = '##'


def traverse_grid(grid):
    start = (find(grid, 'AA'), 0)
    queue = [start]
    distances = {start: 0}
    queue_index = 0
    level_limit = 30
    while queue_index < len(queue):
        (coords, level) = queue[queue_index]
        queue_index += 1
        distance = distances[(coords, level)]
        print(f'({coords.y:3} {coords.x:3}) {level:2} {distance:5}')
        char = grid.value(coords)
        if char == 'ZZ':
            if level == 0:
                return distance
            else:
                continue
        if char != '..' and char != 'AA':
            if char.islower():
                portal = (find_all(grid, char.upper())[0], level + 1)
                if level < level_limit and portal not in queue:
                    queue.append(portal)
                    distances[portal] = distance + 1
            else:
                portal = (find_all(grid, char.lower())[0], level - 1)
                if level > 0 and portal not in queue:
                    queue.append(portal)
                    distances[portal] = distance + 1
        for neighbour in coords.four_neighbours():
            if grid.value(neighbour) != '##':
                location = (neighbour, level)
                if location not in queue:
                    queue.append(location)
                    distances[location] = distance + 1

    return None


def main():
    # lines = get_lines('example.txt')
    # lines = get_lines('example2.txt')
    lines = get_lines('input.txt')

    grid = OldGrid(lines)
    clean_up_grid(grid)
    grid.add_border('##')

    # print(grid)

    distance = traverse_grid(grid)
    print(distance)


if __name__ == '__main__':
    print()
    main()
