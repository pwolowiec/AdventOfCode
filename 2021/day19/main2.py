import itertools

from multiset import Multiset

from my_tools import *


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    scanners = split_input(lines)

    distances = get_all_distances(scanners)

    scanner_positions = {0: Coords3(0, 0, 0)}
    queue = [0]
    while len(queue) > 0:
        current_index = queue.pop()
        current_scanner = scanners[current_index]
        current_distances = distances[current_index]
        for other_index, other_scanner in enumerate(scanners):
            if other_index not in scanner_positions:
                other_distances = distances[other_index]
                r, s = get_relative_position(current_distances, other_distances, current_scanner, other_scanner)
                if r:
                    scanners[other_index] = s
                    scanner_positions[other_index] = -r
                    queue.append(other_index)

    max_distance = 0
    for scanner1 in scanner_positions.values():
        for scanner2 in scanner_positions.values():
            max_distance = max(max_distance, get_manhattan_distance(scanner1, scanner2))
    print(max_distance)


def split_input(lines):
    return [list(map(Coords3.from_str, s.split('\n')[1:])) for s in '\n'.join(lines).split('\n\n')]


def get_all_distances(scanners):
    all_distances = dict()
    for scanner_index, scanner in enumerate(scanners):
        all_distances[scanner_index] = get_scanner_distances(scanner)
    return all_distances


def get_scanner_distances(scanner):
    scanner_distances = []
    for beacon1 in scanner:
        beacon_distances = Multiset()
        for beacon2 in scanner:
            if beacon1 != beacon2:
                beacon_distances.set(get_squared_distance(beacon1, beacon2))
        scanner_distances.append(beacon_distances)
    return scanner_distances


def get_relative_position(distances1, distances2, scanner1, scanner2):
    possible_scanner_positions = []
    for i1, beacon1 in enumerate(scanner1):
        for i2, beacon2 in enumerate(scanner2):
            if len(distances1[i1] & distances2[i2]) >= 11:
                possible_scanner_positions.append(list(map(lambda c: c - beacon1, get_all_configurations(beacon2))))
    if len(possible_scanner_positions) >= 12:
        relative_position = set.intersection(*(map(set, possible_scanner_positions))).pop()
        configuration_index = possible_scanner_positions[0].index(relative_position)
        rotated_scanner2 = map(lambda x: list(get_all_configurations(x))[configuration_index], scanner2)
        updated_scanner2 = get_shifted_scanner(rotated_scanner2, relative_position)
        return relative_position, updated_scanner2
    return None, None


def get_all_configurations(coords):
    for p in itertools.permutations(range(3)):
        for sign_x in [-1, 1]:
            for sign_y in [-1, 1]:
                for sign_z in [-1, 1]:
                    yield Coords3(
                        sign_x * coords[p[0]],
                        sign_y * coords[p[1]],
                        sign_z * coords[p[2]],
                    )


def get_shifted_scanner(scanner, relative_position):
    return list([p - relative_position for p in scanner])


def get_squared_distance(coords1, coords2):
    return sum(pow(coords1[i] - coords2[i], 2) for i in range(3))


def get_manhattan_distance(coords1, coords2):
    return sum(abs(coords1[i] - coords2[i]) for i in range(3))


if __name__ == '__main__':
    print()
    main()
