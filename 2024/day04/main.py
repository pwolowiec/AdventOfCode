from my_tools import *


def main():
    lines = get_lines('example.txt')
    # lines = get_lines('input.txt')

    grid = Grid(lines)

    print(part1(grid))
    print(part2(grid))


def part1(grid):
    def is_xmas(coords, direction):
        for distance, letter in enumerate('XMAS'):
            if grid[coords + direction * distance] != letter:
                return False
        return True

    count = 0
    for coords in grid.get_all_coords():
        if grid[coords] == 'X':
            for direction in Coords.eight_neighbour_directions():
                if is_xmas(coords, direction):
                    count += 1
    return count


def part2(grid):
    def is_xmas(coords):
        s1 = {grid[coords + Coords.north_east], grid[coords + Coords.south_west]}
        s2 = {grid[coords + Coords.north_west], grid[coords + Coords.south_east]}
        return s1 == s2 == {'M', 'S'}

    count = 0
    for coords in grid.get_all_coords():
        if grid[coords] == 'A' and is_xmas(coords):
            count += 1
    return count


if __name__ == '__main__':
    print()
    main()
