from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    # no_of_iterations = 2
    # no_of_iterations = 5
    no_of_iterations = 18

    rules = parse_lines(lines)

    pattern = get_lines("pattern.txt")
    grid = OldGrid(pattern)

    for i in range(no_of_iterations):
        print(f'Iteration {i + 1:2} out of {no_of_iterations}')
        grid = transform(grid, rules)
    print(grid.count('#'))


def parse_lines(lines):
    rules = {}
    for line in lines:
        x, y = line.split(' => ')
        y = y.split('/')
        rules[x] = y
    return rules


def transform(grid, rules):
    size = grid.width
    if size % 2 == 0:
        block_size = 2
    else:
        block_size = 3

    new_grid = AdaptiveGrid('')
    block_size_coords = Coords(block_size, block_size)
    for y in range(size // block_size):
        for x in range(size // block_size):
            input_block_coords = Coords(y * block_size, x * block_size)
            output_block_coords = Coords(y * (block_size + 1), x * (block_size + 1))
            subgrid = get_subgrid(grid, input_block_coords, block_size_coords)
            subgrid = change_subgrid(rules, subgrid, block_size)
            for coords, value in subgrid.get_all_items():
                coords += output_block_coords
                new_grid.set(coords, value)

    return adaptive_grid_to_grid(new_grid)


def change_subgrid(rules, subgrid, block_size):
    for _ in range(2):
        for _ in range(4):
            s = get_grid_code_string(subgrid, block_size)
            if s in rules:
                return OldGrid(rules[s])
            subgrid.rotate_clockwise()
        subgrid.flip_horizontally()


def adaptive_grid_to_grid(grid):
    return OldGrid(str(grid)[:-2].split('\n'))


def get_subgrid(grid, start, size):
    g = []
    for y in range(start.y, start.y + size.y):
        s = ''
        for x in range(start.x, start.x + size.x):
            s += str(grid.value(Coords(y, x)))
        g.append(s)
    return OldGrid(g)


def get_grid_code_string(grid, size):
    s = ''
    for y in range(size):
        for x in range(size):
            s += str(grid.value(Coords(y, x)))
        s += '/'
    return s[:-1]


if __name__ == '__main__':
    print()
    main()
