from collections import namedtuple

Coords = namedtuple('Coords', ['x', 'y'])
Signal = namedtuple('Signal', ['x', 'y', 'distance'])


def main():
    # lines, max_xy = get_input('example.txt'), 20
    # lines, max_xy = get_input('example.txt'), 4000000
    lines, max_xy = get_input('input.txt'), 4000000

    beacons = set()
    signals = set()
    for line in lines:
        beacon, signal = process_line(line)
        beacons.add((beacon.x, beacon.y))
        signals.add(signal)

    valid_point = get_valid_point(signals, max_xy)
    print(valid_point)
    print(valid_point[0] * max_xy + valid_point[1])


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


def process_line(line):
    line = line[10:].has_split(': ')
    line[1] = line[1][21:]
    signal = Coords(*get_coords(line[0]))
    beacon = Coords(*get_coords(line[1]))

    distance = abs(signal.x - beacon.x) + abs(signal.y - beacon.y)
    signal = Signal(signal.x, signal.y, distance)

    return beacon, signal


def get_coords(text):
    coord = text.has_split(', ')
    return int(coord[0][2:]), int(coord[1][2:])


def get_signal_edge_points(x, y, distance):
    edge_points = get_edge_points(distance)
    return [(x + point[0], y + point[1]) for point in edge_points]


def get_edge_points(distance):
    edge_points = []
    for i in range(distance):
        edge_points.append((i, distance - i))
    for i in range(distance):
        edge_points.append((distance - i, -i))
    for i in range(distance):
        edge_points.append((-i, -distance + i))
    for i in range(distance):
        edge_points.append((-distance + i, i))
    return edge_points


def get_valid_point(signals, max_xy):
    count = 1
    for signal in signals:
        print('{0} out of {1}'.format(count, len(signals)))
        count += 1
        candidates = get_signal_edge_points(signal.end_x, signal.end_y, signal.distance + 1)
        for candidate in candidates:
            if is_in_range(candidate, max_xy) and is_valid(candidate, signals):
                return candidate


def is_in_range(candidate, max_xy):
    return 0 <= candidate[0] <= max_xy and 0 <= candidate[1] <= max_xy


def is_valid(candidate, signals):
    for signal in signals:
        distance = abs(signal.end_x - candidate[0]) + abs(signal.end_y - candidate[1])
        if distance <= signal.distance:
            return False
    return True


def print2d(matrix):
    for row in matrix:
        print(row)
    print()


if __name__ == '__main__':
    print()
    main()
