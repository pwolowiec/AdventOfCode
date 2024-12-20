from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    grid = Grid(lines)
    antennas = defaultdict(lambda: [])
    for coords, value in grid.get_all_items():
        if value != '.':
            antennas[value].append(coords)

    print(part1(antennas, grid))
    print(part2(antennas, grid))


def part1(antennas, grid):
    antinodes = set()
    for antenna in antennas.values():
        for i, c1 in enumerate(antenna):
            for c2 in antenna[i + 1:]:
                antinodes.add(c1 * 2 - c2)
                antinodes.add(c2 * 2 - c1)
    bounded_antinodes = set()
    for antinode in antinodes:
        if is_bounded(antinode, grid):
            bounded_antinodes.add(antinode)
    return len(bounded_antinodes)


def part2(antennas, grid):
    antinodes = set()
    for antenna in antennas.values():
        for i, c1 in enumerate(antenna):
            for c2 in antenna[i + 1:]:
                d = c1 - c2
                for j in integers_from(0):
                    antinode = c1 + d * j
                    if is_bounded(antinode, grid):
                        antinodes.add(antinode)
                    else:
                        break
                for j in integers_from(0):
                    antinode = c1 + d * -j
                    if is_bounded(antinode, grid):
                        antinodes.add(antinode)
                    else:
                        break
    return len(antinodes)


def is_bounded(antinode, grid):
    return grid.low.y <= antinode.y < grid.high.y and grid.low.x <= antinode.x < grid.high.x


if __name__ == '__main__':
    print()
    main()
