from queue import PriorityQueue

from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    print(part1(lines))
    print(part2(lines))  # 148953813588570 is too big
                         # 136221441703986 is too big


def part1(lines):
    return sum(int(line[:3]) * sequence1('A' + line) for line in lines)


def part2(lines):
    return sum(int(line[:3]) * sequence2('A' + line) for line in lines)


def sequence_cost(cost, seq):
    nc = 0
    seq = 'A' + seq + 'A'
    for c, d in zip(seq[:-1], seq[1:]):
        nc += cost[c][d]
    return nc


def sequence2(line, iterations=25):
    arrow_options = 'A^>v<'
    arrow_sequences = {
        'A': {'A': [''], '^': ['<'], '>': ['v'], 'v': ['<v', 'v<'], '<': ['v<<']},
        '^': {'A': ['>'], '^': [''], '>': ['v>', '>v'], 'v': ['v'], '<': ['v<']},
        '>': {'A': ['^'], '^': ['^<', '<^'], '>': [''], 'v': ['<'], '<': ['<<']},
        'v': {'A': ['^>', '>^'], '^': ['^'], '>': ['>'], 'v': [''], '<': ['<']},
        '<': {'A': ['>>^'], '^': ['>^'], '>': ['>>'], 'v': ['>'], '<': ['']},
    }

    cost = defaultdict(lambda: defaultdict(int))
    for a in arrow_options:
        for b in arrow_options:
            cost[a][b] = len(arrow_sequences[a][b][0]) + 1
    for _ in range(iterations - 1):
        new_cost = defaultdict(lambda: defaultdict(int))
        for a in arrow_options:
            for b in arrow_options:
                new_cost[a][b] = min(sequence_cost(cost, seq) for seq in arrow_sequences[a][b])
        cost = new_cost

    grid = Grid([
        '789',
        '456',
        '123',
        '#0A'
    ], default_symbol='#')
    paths = defaultdict(lambda: defaultdict(lambda: []))
    for coords2, value2 in list(grid.get_all_items()):
        if value2 == '#':
            continue
        for coords1, value1 in list(grid.get_all_items()):
            if value1 == '#':
                continue
            if coords1.x >= coords2.x and coords1.y >= coords2.y:
                if coords2.x != 0 or coords1.y != 3:
                    paths[value1][value2].append(
                        'A' + '<' * (coords1.x - coords2.x) + '^' * (coords1.y - coords2.y) + 'A')
                paths[value1][value2].append('A' + '^' * (coords1.y - coords2.y) + '<' * (coords1.x - coords2.x) + 'A')
            elif coords1.x >= coords2.x and coords1.y < coords2.y:
                paths[value1][value2].append('A' + '<' * (coords1.x - coords2.x) + 'v' * (coords2.y - coords1.y) + 'A')
                paths[value1][value2].append('A' + 'v' * (coords2.y - coords1.y) + '<' * (coords1.x - coords2.x) + 'A')
            elif coords1.x < coords2.x and coords1.y >= coords2.y:
                paths[value1][value2].append('A' + '>' * (coords2.x - coords1.x) + '^' * (coords1.y - coords2.y) + 'A')
                paths[value1][value2].append('A' + '^' * (coords1.y - coords2.y) + '>' * (coords2.x - coords1.x) + 'A')
            elif coords1.x < coords2.x and coords1.y < coords2.y:
                paths[value1][value2].append('A' + '>' * (coords2.x - coords1.x) + 'v' * (coords2.y - coords1.y) + 'A')
                if coords1.x != 0 or coords2.y != 3:
                    paths[value1][value2].append(
                        'A' + 'v' * (coords2.y - coords1.y) + '>' * (coords2.x - coords1.x) + 'A')

    distances = []
    for start, end in zip(line[:-1], line[1:]):
        distance = min(get_path_cost(cost, path) for path in paths[start][end])
        distances.append(distance)

    return sum(distances)


def get_path_cost(cost, path):
    distance = 0
    for a, b in zip(path[:-1], path[1:]):
        distance += cost[a][b]
    return distance


def sequence1(line):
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

    objectives = [
        (x, 'A', 'A') for x in line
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

    return sum(distances) + len(line) - 1


def sequence11(line):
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
            (neighbours[(value1, direction.to_arrow(), 'A', 'A')]
             .append((neighbour1, direction.to_arrow(), 'A', 'A')))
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
                neighbours[(value1, value2, direction.to_arrow(), 'A')].append(
                    (value1, neighbour2, direction.to_arrow(), 'A'))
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
                    neighbours[(value1, value2, value3, direction.to_arrow())].append(
                        (value1, value2, neighbour3, direction.to_arrow()))
    for coords1, value1 in grid1.get_all_items():
        if value1 == '#':
            continue
        for coords2, value2 in grid2.get_all_items():
            if value2 == '#':
                continue
            for coords3, value3 in grid2.get_all_items():
                if value3 == '#':
                    continue
                for coords4, value4 in grid2.get_all_items():
                    if value4 == '#':
                        continue
                    for direction in Coords.four_neighbour_directions():
                        neighbour4 = grid2[coords4 + direction]
                        if neighbour4 == '#':
                            continue
                        (neighbours[(value1, value2, value3, value4)]
                         .append((value1, value2, value3, neighbour4)))

    objectives = [
        (x, 'A', 'A', 'A') for x in line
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

    return sum(distances) + len(line) - 1


if __name__ == '__main__':
    print()
    main()
