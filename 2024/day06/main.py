from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    grid = Grid(lines, '')
    coords, direction = find_guard(grid)
    grid[coords] = '.'

    print(part1(grid, coords, direction))
    print(part2(grid, coords, direction))


def find_guard(grid):
    for coords, value in grid.get_all_items():
        if value not in ['#', '.']:
            return coords, Coords.from_arrow(value)


def part1(grid, coords, direction):
    return len(path(grid, coords, direction))


def path(grid, coords, direction):
    visited = set()
    while grid[coords] != '':
        visited.add(coords)
        if grid[coords + direction] == '#':
            direction = direction.rotated_clockwise()
        else:
            coords += direction
    return visited


def part2(grid, coords, direction):
    count = 0
    candidates = path(grid, coords, direction)
    candidates.remove(coords)
    for candidate in candidates:
        grid[candidate] = '#'
        if would_make_a_loop(grid, coords, direction):
            count += 1
        grid[candidate] = '.'
    return count


def would_make_a_loop(grid, coords, direction):
    visited = set()
    while grid[coords] != '':
        if(coords, direction) in visited:
            return True
        visited.add((coords, direction))
        if grid[coords + direction] == '#':
            direction = direction.rotated_clockwise()
        else:
            coords += direction
    return False


if __name__ == '__main__':
    print()
    main()
