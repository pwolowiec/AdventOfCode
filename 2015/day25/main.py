from my_tools import *


def index_for(row, column):
    cc = column * (column - 1) // 2
    rr = (row - 1) * (row - 2) // 2
    return row * column + cc + rr


def main():
    row = 2981
    column = 3075
    x0 = 20151125
    mul = 252533
    mod = 33554393

    index = index_for(row, column)

    print(value(x0, mul, mod, index))


def value(x0, mul, mod, index):
    return fast_pow(mul, index - 1, mod) * x0 % mod


if __name__ == '__main__':
    print()
    main()
