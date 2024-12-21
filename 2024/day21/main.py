from queue import PriorityQueue

from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    print(part1(lines))
    print(part2(lines))


def part1(lines):
    return sum(int(line[:3]) * sequence(line, get_neighbours1()) for line in lines)


def part2(lines):
    return sum(int(line[:3]) * sequence(line, get_neighbours1()) for line in lines)


def sequence(line, neighbours):
    objectives = [
        (x, 'A', 'A') for x in 'A' + line
    ]

    distances = []
    for start, end in zip(objectives[:-1], objectives[1:]):
        visited = set()
        queue = PriorityQueue()
        queue.put((0, start))
        while not queue.empty():
            distance, vertex = queue.get()
            if vertex in visited:
                continue
            visited.add(vertex)
            if vertex == end:
                distances.append(distance)
                break
            for neighbour in neighbours[vertex]:
                if neighbour not in visited:
                    queue.put((distance + 1, neighbour))

    return sum(distances) + 4


def get_neighbours1():
    grid1 = Grid([
        '789',
        '456',
        '123',
        '#0A'
    ], default_symbol='#')
    grid2 = Grid([
        '#^A',
        '<v>'
    ], default_symbol='#')
    neighbours = defaultdict(lambda: [])
    for coords1, value1 in grid1.get_all_items():
        if value1 == '#':
            continue
        for direction in Coords.four_neighbour_directions():
            neighbour1 = grid1[coords1 + direction]
            if neighbour1 == '#':
                continue
            neighbours[(value1, direction.to_arrow(), 'A')].append((neighbour1, direction.to_arrow(), 'A'))
    for coords1, value1 in grid1.get_all_items():
        if value1 == '#':
            continue
        for coords2, value2 in grid2.get_all_items():
            if value2 == '#':
                continue
            for direction in Coords.four_neighbour_directions():
                neighbour2 = grid2[coords2 + direction]
                if neighbour2 == '#':
                    continue
                neighbours[(value1, value2, direction.to_arrow())].append((value1, neighbour2, direction.to_arrow()))
    for coords1, value1 in grid1.get_all_items():
        if value1 == '#':
            continue
        for coords2, value2 in grid2.get_all_items():
            if value2 == '#':
                continue
            for coords3, value3 in grid2.get_all_items():
                if value3 == '#':
                    continue
                for direction in Coords.four_neighbour_directions():
                    neighbour3 = grid2[coords3 + direction]
                    if neighbour3 == '#':
                        continue
                    neighbours[(value1, value2, value3)].append((value1, value2, neighbour3))
    return neighbours


def get_neighbours2():
    grid1 = Grid([
        '789',
        '456',
        '123',
        '#0A'
    ], default_symbol='#')
    grid2 = Grid([
        '#^A',
        '<v>'
    ], default_symbol='#')

    neighbours = defaultdict(lambda: [])
    for coords1, value1 in grid1.get_all_items():
        if value1 == '#':
            continue
        for direction in Coords.four_neighbour_directions():
            neighbour1 = grid1[coords1 + direction]
            if neighbour1 == '#':
                continue
            neighbours[(value1, direction.to_arrow(), 'A')].append((neighbour1, direction.to_arrow(), 'A'))
    for coords1, value1 in grid1.get_all_items():
        if value1 == '#':
            continue
        for coords2, value2 in grid2.get_all_items():
            if value2 == '#':
                continue
            for direction in Coords.four_neighbour_directions():
                neighbour2 = grid2[coords2 + direction]
                if neighbour2 == '#':
                    continue
                neighbours[(value1, value2, direction.to_arrow())].append((value1, neighbour2, direction.to_arrow()))
    for coords1, value1 in grid1.get_all_items():
        if value1 == '#':
            continue
        for coords2, value2 in grid2.get_all_items():
            if value2 == '#':
                continue
            for coords3, value3 in grid2.get_all_items():
                if value3 == '#':
                    continue
                for direction in Coords.four_neighbour_directions():
                    neighbour3 = grid2[coords3 + direction]
                    if neighbour3 == '#':
                        continue
                    neighbours[(value1, value2, value3)].append((value1, value2, neighbour3))
    return neighbours


if __name__ == '__main__':
    print()
    main()
