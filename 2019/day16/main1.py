import numpy as np

from my_tools import *


def get_multiplication_matrix(size):
    cycle = [0, 1, 0, -1]

    matrix = []
    for i in range(size):
        row = []
        for j in range(size):
            cycle_index = j // (i + 1)
            row.append(cycle[cycle_index % 4])
        matrix.append(row)
    last_row = matrix.pop()
    matrix.insert(0, last_row)
    return matrix


def main():
    # lines = get_lines('example.txt')  # 24176176, 73745418, 52432133
    lines = get_lines('input.txt')

    times = 100

    for line in lines:
        line = '0' + line

        matrix = np.array(get_multiplication_matrix(len(line)))

        number = list(map(int, line))

        for _ in range(times):
            number = np.matmul(matrix, number)
            number = [abs(x) % 10 for x in number]
            # print(''.join(map(str, number)))

        print(''.join(map(str, number[1:9])))


if __name__ == '__main__':
    print()
    main()
