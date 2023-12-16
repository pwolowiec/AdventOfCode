import ast
import functools

from numpy import sign


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


def print2d(matrix):
    for row in matrix:
        print(row)
    print()


def to_list(text):
    return ast.literal_eval(text)


def are_in_right_order(left, right):
    # print(left, right)

    if isinstance(left, int) and isinstance(right, int):
        return sign(right - left)
    if isinstance(left, int):
        return are_in_right_order([left], right)
    if isinstance(right, int):
        return are_in_right_order(left, [right])

    len_l = len(left)
    len_r = len(right)
    for i in range(min(len_l, len_r)):
        x = are_in_right_order(left[i], right[i])
        if x != 0:
            return x
    return sign(len_r - len_l)


def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    a = [[2]]
    b = [[6]]
    packages = [a, b]
    for i in range((len(lines) + 1) // 3):
        packages.append(to_list(lines[3*i]))
        packages.append(to_list(lines[3*i+1]))

    packages.sort(reverse=True, key=functools.cmp_to_key(are_in_right_order))

    # print2d(packages)

    ia = packages.index(a) + 1
    ib = packages.index(b) + 1

    print(ia*ib)


if __name__ == '__main__':
    print()
    main()
