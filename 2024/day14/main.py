from math import prod

from my_tools import *


def main():
    # lines, turns, width, height = get_lines('example.txt'), 100, 11, 7
    lines, turns, width, height = get_lines('input.txt'), 100, 101, 103

    positions = []
    velocities = []

    for line in lines:
        numbers = extract_numbers(line)
        positions.append(Coords(numbers[1], numbers[0]))
        velocities.append(Coords(numbers[3], numbers[2]))

    # print(part1(positions, velocities, turns, width, height))
    part2(positions, velocities, width, height) # 7774


def part1(positions, velocities, turns, width, height):
    positions = move_robots(positions, velocities, width, height, turns)

    quadrants = [0, 0, 0, 0]
    for robot in positions:
        if robot.y < height // 2 and robot.x < width // 2:
            quadrants[0] += 1
        elif robot.y > height // 2 and robot.x < width // 2:
            quadrants[1] += 1
        elif robot.y < height // 2 and robot.x > width // 2:
            quadrants[2] += 1
        elif robot.y > height // 2 and robot.x > width // 2:
            quadrants[3] += 1
    return prod(quadrants)


def part2(positions, velocities, width, height):
    skip = 98
    turns = 101
    repeat = 90

    positions = move_robots(positions, velocities, width, height, skip)

    for i in range(repeat):
        grid = Grid([''], '.')
        grid.high = Coords(height, width)
        for robot in positions:
            grid[robot] = '#'

        print(skip + turns * i)
        print(grid)

        positions = move_robots(positions, velocities, width, height, turns)


def move_robots(positions, velocities, width, height, turns=1):
    new_positions = []
    for p, v in zip(positions, velocities):
        p += v * turns
        new_positions.append(Coords(p.y % height, p.x % width))
    return new_positions



if __name__ == '__main__':
    print()
    main()
