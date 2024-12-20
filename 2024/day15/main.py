from my_tools import *


def main():
    # blocks = get_blocks_of_lines('example.txt')  # 2028
    # blocks = get_blocks_of_lines('example2.txt') # 10092
    # blocks = get_blocks_of_lines('example3.txt') # 10092
    blocks = get_blocks_of_lines('input.txt')

    grid_text = blocks[0]
    lines = blocks[1]

    instructions = []
    for line in lines:
        for char in line:
            instructions.append(Coords.from_arrow(char))

    # print(part1(grid_text, instructions))
    print(part2(grid_text, instructions))


def part1(grid_text, instructions):
    grid = Grid(grid_text)
    robot = grid.find_first('@')

    for direction in instructions:
        robot = move1(grid, robot, direction)

    return evaluate(grid, 'O')


def move1(grid, coords, direction):
    new_coords = coords + direction
    if grid[new_coords] == 'O':
        move1(grid, new_coords, direction)
    if grid[new_coords] == '.':
        grid[coords], grid[new_coords] = grid[new_coords], grid[coords]
        return new_coords
    return coords


def part2(grid_text, instructions):
    new_grid_text = []
    for line in grid_text:
        new_grid_text.append(''.join(map(transform, line)))
    grid = Grid(new_grid_text)
    robot = grid.find_first('@')

    for direction in instructions:
        robot = move2(grid, robot, direction)

    return evaluate(grid, '[')


def transform(char):
    return {
        '#': '##',
        'O': '[]',
        '.': '..',
        '@': '@.',
    }[char]


def move2(grid, coords, direction):
    def can_move(c):
        nc = c + direction
        if grid[nc] == '.':
            return True
        if grid[nc] in '[]':
            if direction in [Coords.west, Coords.east]:
                return can_move(nc)
            if grid[nc] == '[':
                return can_move(nc) and can_move(nc + Coords.east)
            else:
                return can_move(nc) and can_move(nc + Coords.west)

        return False

    if grid[coords] == '.':
        return None

    new_coords = coords + direction

    if grid[new_coords] in '[]':
        if direction in [Coords.west, Coords.east]:
            move2(grid, new_coords, direction)
        else:
            if grid[new_coords] == '[':
                new_coords2 = new_coords + Coords.east
            else:
                new_coords2 = new_coords + Coords.west
            if can_move(new_coords) and can_move(new_coords2):
                move2(grid, new_coords, direction)
                move2(grid, new_coords2, direction)

    if grid[new_coords] == '.':
        grid[coords], grid[new_coords] = grid[new_coords], grid[coords]
        coords = new_coords

    return coords


def evaluate(grid, box):
    total = 0
    for coords, value in grid.get_all_items():
        if value == box:
            total += 100 * coords.y + coords.x
    return total


if __name__ == '__main__':
    print()
    main()
