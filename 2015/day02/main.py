from my_tools import *


def process1(line):
    a, b, c = map(int, line.split('x'))
    ab, bc, ca = a * b, b * c, c * a
    area = 2 * (ab + bc + ca) + min(ab, bc, ca)
    return area


def process2(line):
    a, b, c = map(int, line.split('x'))
    ab, bc, ca = a + b, b + c, c + a
    return 2 * min(ab, bc, ca) + (a * b * c)


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    print(sum(map(process1, lines)))
    print(sum(map(process2, lines)))


if __name__ == '__main__':
    print()
    main()
