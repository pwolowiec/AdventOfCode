from queue import PriorityQueue

from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    grid = Grid(lines)
    distances = calculate_distances(grid)

    # print(part1(distances))
    print(part2(distances))


def part1(distances):
    time_saves = defaultdict(int)
    for coords in distances:
        for direction in Coords.four_neighbour_directions():
            neighbour = coords + direction * 2
            if neighbour in distances:
                time_save = distances[coords] - distances[neighbour] - 2
                if time_save > 0:
                    time_saves[time_save] += 1

    return count_big_time_saves(time_saves)


def part2(times):
    time_saves = defaultdict(int)
    for coords1, time1 in times.items():
        for coords2, time2 in times.items():
            distance = Coords.manhattan_distance(coords1, coords2)
            time_save = time1 - time2 - distance
            if distance <= 20 and time_save > 0:
                time_saves[time_save] += 1

    return count_big_time_saves(time_saves)


def calculate_distances(grid):
    start = grid.find_first('S')
    end = grid.find_first('E')
    grid[start] = '.'
    distances = dict()
    queue = PriorityQueue()
    queue.put((0, end))
    while not queue.empty():
        distance, coords = queue.get()
        if coords in distances:
            continue
        distances[coords] = distance

        for neighbour in coords.four_neighbours():
            if neighbour not in distances and grid[neighbour] != '#':
                queue.put((distance + 1, neighbour))
    return distances


def count_big_time_saves(time_saves):
    return sum(count for save, count in time_saves.items() if save >= 100)


if __name__ == '__main__':
    print()
    main()
