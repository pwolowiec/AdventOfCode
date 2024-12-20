from my_tools import *


def main():
    lines = get_lines('example.txt')
    # lines = get_lines('input.txt')

    grid = OldGrid(lines)
    grid.add_border('#')

    print(part2(grid))


def part1(grid):
    start = Coords(0, 1)
    end = Coords(grid.height - 1, grid.width - 2)
    visited = set()
    stack = [(start, False, 0)]
    longest_path = 0
    while stack:
        node, is_exit, path = stack.pop()
        if is_exit:
            visited.remove(node)
            continue
        if node == end:
            longest_path = max(longest_path, path)
            continue
        if node in visited:
            continue
        visited.add(node)
        stack.append((node, True, path))
        for neighbour_direction in node.four_neighbour_directions():
            neighbour = node + neighbour_direction
            value = grid.value(neighbour)
            if value == '#':
                continue
            if value != '.' and Coords.from_arrow(value) != neighbour_direction:
                continue
            stack.append((neighbour, False, path + 1))
    return longest_path


def part2(grid):
    start = Coords(0, 1)
    end = Coords(grid.height - 1, grid.width - 2)

    crossroads = get_crossroads(grid, start, end)
    distances = get_distances(grid, crossroads)
    longest_path = get_longest_path_between_crossroads(distances, end, start)
    return longest_path


def get_longest_path_between_crossroads(distances, end, start):
    visited = set()
    stack = [(start, False, 0)]
    longest_path = 0
    while stack:
        node, is_exit, path = stack.pop()
        if is_exit:
            visited.remove(node)
            continue
        if node == end:
            longest_path = max(longest_path, path)
            continue
        if node in visited:
            continue
        visited.add(node)
        stack.append((node, True, path))
        for neighbour, distance in distances[node].items():
            stack.append((neighbour, False, path + distance))
    return longest_path


def get_distances(grid, crossroads):
    distances = dict()
    for crossroad in crossroads:
        paths = dict()
        visited = set()
        stack = [(crossroad, 0)]
        while stack:
            node, path = stack.pop()
            if node != crossroad and node in crossroads:
                paths[node] = path
                continue
            if node in visited:
                continue
            visited.add(node)
            for neighbour in node.four_neighbours():
                if grid.value(neighbour) != '#':
                    stack.append((neighbour, path + 1))
        distances[crossroad] = paths
    return distances


def get_crossroads(grid, start, end):
    crossroads = {start, end}
    for coords in grid.get_all_coords():
        if grid.value(coords) == '#':
            continue
        s = len([1 for neighbour in coords.four_neighbours() if grid.value(neighbour) != '#'])
        if s > 2:
            crossroads.add(coords)
    return crossroads


if __name__ == '__main__':
    print()
    main()
