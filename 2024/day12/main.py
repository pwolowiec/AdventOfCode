from my_tools import *


def main():
    # lines = get_lines('example.txt')
    # lines = get_lines('example2.txt')
    lines = get_lines('input.txt')

    grid = Grid(lines)

    print(part1(grid))
    print(part2(grid))


def part1(grid):
    visited = set()

    def visit(coords):
        visited.add(coords)
        area, perimeter = 1, 0
        for neighbour in coords.four_neighbours():
            if grid[neighbour] != grid[coords]:
                perimeter += 1
            elif neighbour not in visited:
                a, p = visit(neighbour)
                area += a
                perimeter += p
        return area, perimeter

    total = 0
    for coords in grid.get_all_coords():
        if coords not in visited:
            a, p = visit(coords)
            total += a * p
    return total


def part2(grid):
    visited = set()

    def visit(coords):
        visited.add(coords)
        area = 1
        sides = {direction: set() for direction in Coords.four_neighbour_directions()}
        for direction in Coords.four_neighbour_directions():
            neighbour = coords + direction
            if grid[neighbour] != grid[coords]:
                sides[direction].add(neighbour)
            elif neighbour not in visited:
                a, s = visit(neighbour)
                area += a
                for k, v in s.items():
                    sides[k] |= v
        return area, sides

    total = 0
    for coords in grid.get_all_coords():
        if coords not in visited:
            a, s = visit(coords)
            c = sum(count_sides(k, v) for k, v in s.items())
            total += a * c
    return total


def count_sides(direction, neighbours):
    visited = set()

    def visit(coords):
        visited.add(coords)
        for d in [direction.rotated_clockwise(), direction.rotated_counterclockwise()]:
            n = coords + d
            if n in neighbours and n not in visited:
                visit(n)

    count = 0
    for neighbour in neighbours:
        if neighbour not in visited:
            count += 1
            visit(neighbour)

    return count


if __name__ == '__main__':
    print()
    main()
