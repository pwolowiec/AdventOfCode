from my_tools import *


def main():
    # lines, width, height = get_lines('example.txt'), 7, 3
    lines, width, height = get_lines('input.txt'), 50, 6

    grid = OldGrid([[0] * width] * height)

    for line in lines:
        a, b = extract_numbers(line)
        if line.startswith('rect'):
            for x in range(a):
                for y in range(b):
                    grid.set_value(Coords(y, x), 1)
        elif line.startswith('rotate row'):
            row = grid.get_row_values(a)
            for x, v in enumerate(row):
                x = (x + b) % width
                grid.set_value(Coords(a, x), v)
        else:
            column = grid.get_column_values(a)
            for y, v in enumerate(column):
                y = (y + b) % height
                grid.set_value(Coords(y, a), v)

    print(sum(grid.get_all_values()))
    grid.apply_to_all(lambda node: {0: '..', 1: '##'}[node.value])
    print(grid)


if __name__ == '__main__':
    print()
    main()
