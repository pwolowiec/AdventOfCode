from my_tools import *


def extract_data(line) -> (str, int, int, int, int):
    if line.startswith('turn on'):
        return '+', *extract_coords(line[8:])
    elif line.startswith('turn off'):
        return '-', *extract_coords(line[9:])
    else:
        return 't', *extract_coords(line[7:])


def extract_coords(line):
    a, b = line.split(' through ')
    ax, ay = a.split(',')
    bx, by = b.split(',')
    return int(ax), int(ay), int(bx), int(by)


def part1(instruction, lights, x, y):
    if instruction == '+':
        lights[x][y] = 1
    elif instruction == '-':
        lights[x][y] = 0
    else:
        lights[x][y] = not lights[x][y]


def part2(instruction, lights, x, y):
    if instruction == '+':
        lights[x][y] += 1
    elif instruction == '-':
        lights[x][y] = max(lights[x][y] - 1, 0)
    else:
        lights[x][y] += 2


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    size = 1000
    lights = [[0] * size for _ in range(size)]

    for line in lines:
        instruction, ax, ay, bx, by = extract_data(line)
        for x in range(ax, bx + 1):
            for y in range(ay, by + 1):
                # part1(instruction, lights, x, y)
                part2(instruction, lights, x, y)
    print(sum(map(sum, lights)))


if __name__ == '__main__':
    print()
    main()
