from my_tools import *


def main():
    lines = get_lines('example.txt')
    # lines = get_lines('input.txt')

    grid = Grid(lines)
    grid.transform_values(int)

    print(part1(grid))
    print(part2(grid))


def part1(grid):
    def trailheads(coords, value=0):
        if grid[coords] != value:
            return set()
        if value == 9:
            return {coords}
        return set.union(*[trailheads(n, value + 1) for n in coords.four_neighbours()])

    return sum(len(trailheads(c)) for c in grid.get_all_coords())


def part2(grid):
    def trailheads(coords, value=0):
        if grid[coords] != value:
            return 0
        if value == 9:
            return 1
        return sum([trailheads(n, value + 1) for n in coords.four_neighbours()])

    return sum(trailheads(c) for c in grid.get_all_coords())


if __name__ == '__main__':
    print()
    main()
