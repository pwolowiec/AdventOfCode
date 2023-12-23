from my_tools import *
from my_tools import AdaptiveGrid, Coords


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    print(evaluate(get_instructions1(lines)))
    print(evaluate(get_instructions2(lines)))


def get_instructions1(lines):
    instructions = []
    for line in lines:
        direction, distance, color = line.split(' ')
        direction = (direction
                     .replace('R', '>')
                     .replace('D', 'v')
                     .replace('L', '<')
                     .replace('U', '^'))
        distance = int(distance)
        direction = Coords.from_arrow(direction)
        instructions.append((direction, distance))
    return instructions


def get_instructions2(lines):
    instructions = []
    for line in lines:
        direction, distance, color = line.split(' ')
        direction = (color[7]
                     .replace('0', '>')
                     .replace('1', 'v')
                     .replace('2', '<')
                     .replace('3', '^'))
        distance = int(color[2:7], 16)
        direction = Coords.from_arrow(direction)
        instructions.append((direction, distance))
    return instructions


def evaluate(instructions, debug=False):
    grid, spaces_y, spaces_x = generate_grid(instructions, '?')
    if debug:
        print(grid)

    add_border(grid, 0)
    if debug:
        print(grid)

    fill_edges(grid, 0)
    if debug:
        print(grid)

    for coords in grid.all_coords():
        if grid.get(coords) == '.':
            grid.set(coords, '?')
    if debug:
        print(grid)

    for coords in grid.all_coords():
        if grid.get(coords) == '?':
            grid.set(coords, spaces_y[coords.y] * spaces_x[coords.x])

    return sum([grid.get(coords) for coords in grid.all_coords()])


def generate_grid(instructions, symbol='o', empty_symbol='.'):
    important_y, important_x = get_important_points(instructions)
    indexes_y, values_y, spaces_y = get_extract_info(important_y)
    indexes_x, values_x, spaces_x = get_extract_info(important_x)

    grid = AdaptiveGrid(empty_symbol)

    position = Coords(0, 0)

    for direction, distance in instructions:
        end_position = position + direction * distance
        while position != end_position:
            p_coords = Coords(indexes_y[position.y], indexes_x[position.x])
            space_coords = p_coords + direction
            next_p_coords = space_coords + direction

            grid.set(space_coords, symbol)
            grid.set(next_p_coords, symbol)

            position = Coords(values_y[next_p_coords.y], values_x[next_p_coords.x])

    return grid, spaces_y, spaces_x


def get_important_points(instructions):
    position = Coords(0, 0)
    important_y = set()
    important_x = set()
    for direction, distance in instructions:
        position += direction * distance
        important_y.add(position.y)
        important_x.add(position.x)
    important_y = sorted(list(important_y))
    important_x = sorted(list(important_x))
    return important_y, important_x


def get_extract_info(important):
    indexes = {v: 2 * i for i, v in enumerate(important)}
    values = {2 * i: v for i, v in enumerate(important)}
    spaces = {k: 1 for k in values.keys()}
    for i in range(1, 2 * len(spaces) - 1, 2):
        spaces[i] = values[i + 1] - values[i - 1] - 1
    return indexes, values, spaces


def add_border(grid, symbol):
    min_position = grid.low - Coords(2, 2)
    max_position = grid.high + Coords(2, 2)
    for x in range(min_position.x, max_position.x + 1):
        grid.set(Coords(min_position.y, x), symbol)
        grid.set(Coords(max_position.y, x), symbol)
    for y in range(min_position.y, max_position.y + 1):
        grid.set(Coords(y, min_position.x), symbol)
        grid.set(Coords(y, max_position.x), symbol)


def fill_edges(grid, symbol, empty_symbol='.'):
    starting_coords = grid.low + Coords(1, 1)
    stack = [starting_coords]
    while stack:
        coords = stack.pop()
        if grid.get(coords) != empty_symbol:
            continue
        grid.set(coords, symbol)
        for neighbour in coords.four_neighbours():
            stack.append(neighbour)


if __name__ == '__main__':
    print()
    main()
