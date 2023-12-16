from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    # total_time = 1000
    total_time = 2503

    all_distances = []
    for line in lines:
        name, speed, fly_time, rest_time = extract_data(line)
        distances = get_distances(total_time, speed, fly_time, rest_time)
        all_distances.append(distances)

    print(max([d[-1] for d in all_distances]))

    n = len(all_distances)
    points = [0] * n
    for t in range(total_time):
        current_distances = [d[t] for d in all_distances]
        lead_distance = max(current_distances)
        for i in range(n):
            if current_distances[i] == lead_distance:
                points[i] += 1
    print(max(points))


def get_distances(total_time, speed, fly_time, rest_time):
    cycle_time = fly_time + rest_time
    distances = []
    distance = 0
    for t in range(total_time):
        t %= cycle_time
        if t < fly_time:
            distance += speed
        distances.append(distance)
    return distances


def extract_data(line):
    name, line = line.split(' can fly ')
    speed, line = line.split(' km/s for ')
    fly_time, line = line.split(' seconds, but then must rest for ')
    rest_time, _ = line.split(' ')
    speed, fly_time, rest_time = int(speed), int(fly_time), int(rest_time)
    return name, speed, fly_time, rest_time


if __name__ == '__main__':
    print()
    main()
