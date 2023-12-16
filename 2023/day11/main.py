from my_tools import *
import numpy as np


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    # empty_line_value = 2
    # empty_line_value = 10
    # empty_line_value = 100
    empty_line_value = 1000000

    a = process_lines(lines)
    x = distances(a, empty_line_value)

    print(x)


def process_lines(lines):
    a = []
    for line in lines:
        a.append(list(map(int, line.replace('.', '0').replace('#', '1'))))
    return np.array(a)


def distances(a, empty_line_value):
    return row_distances(a, empty_line_value) + row_distances(a.T, empty_line_value)


def row_distances(a, empty_line_value):
    rows = a.sum(axis=1, dtype='int64')
    c = np.cumsum(rows)
    row_index = get_indexes(rows, empty_line_value)

    s = 0
    for i, value in enumerate(rows):
        s += value * row_index[i] * (c[i - 1] - c[-1] + c[i])
    return s


def get_indexes(rows, empty_line_value):
    row_index = np.minimum(rows, np.ones(rows.size, dtype=int), dtype='int64')
    row_index[row_index == 0] = empty_line_value
    row_index[0] = 0
    row_index = np.cumsum(row_index)
    return row_index


if __name__ == '__main__':
    print()
    main()
