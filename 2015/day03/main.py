from my_tools import *


def process1(line):
    position = Coords(0, 0)
    visited = {position}
    for a in line:
        position += Coords.from_arrow(a)
        visited.add(position)
    return len(visited)


def process2(line):
    start = Coords(0, 0)
    position = [start, start]
    visited = {start}
    for i, a in enumerate(line):
        position[i % 2] += Coords.from_arrow(a)
        visited.add(position[i % 2])
    return len(visited)


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    for line in lines:
        print(process1(line))
        print(process2(line))
        print()


if __name__ == '__main__':
    print()
    main()
