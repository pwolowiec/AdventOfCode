import numpy as np


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


def main():
    # lines = get_input('example.txt')
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    length = 10

    rope = [[0, 0] for _ in range(length)]

    visited = set()
    visited.add((rope[-1][0], rope[-1][1]))

    for line in lines:
        if line[0] == 'R':
            (xd, yd) = (1, 0)
        elif line[0] == 'L':
            (xd, yd) = (-1, 0)
        elif line[0] == 'U':
            (xd, yd) = (0, 1)
        else:
            (xd, yd) = (0, -1)
        count = int(line[2:])

        for i in range(count):
            rope[0][0] += xd
            rope[0][1] += yd

            for r in range(1, length):
                if rope[r][0] == rope[r - 1][0] - 2:
                    rope[r][0] += 1
                    rope[r][1] += np.sign(rope[r - 1][1] - rope[r][1])

                if rope[r][0] == rope[r - 1][0] + 2:
                    rope[r][0] -= 1
                    rope[r][1] += np.sign(rope[r - 1][1] - rope[r][1])

                if rope[r][1] == rope[r - 1][1] - 2:
                    rope[r][1] += 1
                    rope[r][0] += np.sign(rope[r - 1][0] - rope[r][0])

                if rope[r][1] == rope[r - 1][1] + 2:
                    rope[r][1] -= 1
                    rope[r][0] += np.sign(rope[r - 1][0] - rope[r][0])

            # for y in range(24, -25, -1):
            #     cc = ''
            #     for x in range(-24, 25):
            #         c = '.'
            #         for r in range(length):
            #             if rope[r][0] == x and rope[r][1] == y:
            #                 c = str(r)
            #                 break
            #         cc += c
            #     print(cc)
            # print()

            visited.add((rope[-1][0], rope[-1][1]))

    # visited = list(visited)
    # visited.sort()
    # print(visited)

    print(len(visited))


if __name__ == '__main__':
    main()
