from my_tools import *


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    height = len(lines)
    width = len(lines[0])

    coords = [Coords(0, 0) for _ in range(5)]
    deltas = [Coords(1, 1), Coords(1, 3), Coords(1, 5), Coords(1, 7), Coords(2, 1)]

    total = 1
    for c, d in zip(coords, deltas):
        tree_count = 0
        while c.y < height:
            if lines[c.y][c.x % width] == '#':
                tree_count += 1
            c += d

        print(tree_count)
        total *= tree_count

    print()
    print(total)


if __name__ == '__main__':
    print()
    main()
