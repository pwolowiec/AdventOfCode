import numpy as np


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


def a_to_0(letter):
    return ord(letter) - ord('a')


def get_matrix_size(matrix):
    return len(matrix), len(matrix[0])


def print2d(matrix):
    for row in matrix:
        print(row)
    print()


def find(matrix, element):
    for row_no, row in enumerate(matrix):
        for col_no, matrix_element in enumerate(row):
            if matrix_element == element:
                return row_no, col_no


def surround_matrix_with_inf(matrix, inf):
    h, w = get_matrix_size(matrix)

    new_matrix = [[inf] * (w + 2)]
    for i in range(h):
        new_matrix.append([inf] + matrix[i] + [inf])
    new_matrix += [[inf] * (w + 2)]
    return new_matrix


def try_to_explore(inf, heights, steps, step, queue, current_height, x, y):
    if current_height > heights[x][y] + 1:
        return
    if steps[x][y] != inf:
        return
    steps[x][y] = step + 1
    queue.append((x, y))


def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    # print2d(lines)

    heights = [list(line) for line in lines]

    start = find(heights, 'S')
    heights[start[0]][start[1]] = 'a'
    end = find(heights, 'E')
    heights[end[0]][end[1]] = 'z'

    h, w = get_matrix_size(heights)
    for y in range(h):
        for x in range(w):
            heights[y][x] = a_to_0(heights[y][x])

    inf = -1
    heights = surround_matrix_with_inf(heights, inf)
    h, w = get_matrix_size(heights)
    start = start[0] + 1, start[1] + 1
    end = end[0] + 1, end[1] + 1

    steps = [[inf] * w for _ in range(h)]
    steps[end[0]][end[1]] = 0

    queue = [end]
    while len(queue) > 0:
        x, y = queue.pop(0)
        if heights[x][y] == 0:
            start = (x, y)
            break
        step = steps[x][y]
        try_to_explore(inf, heights, steps, step, queue, heights[x][y], x-1, y)
        try_to_explore(inf, heights, steps, step, queue, heights[x][y], x+1, y)
        try_to_explore(inf, heights, steps, step, queue, heights[x][y], x, y-1)
        try_to_explore(inf, heights, steps, step, queue, heights[x][y], x, y+1)

    print(steps[start[0]][start[1]])


if __name__ == '__main__':
    print()
    main()
