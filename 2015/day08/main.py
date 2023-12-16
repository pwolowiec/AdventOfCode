from my_tools import *
import ast


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    print(sum(map(dif, lines)))
    print(sum(map(add, lines)))


def dif(line):
    return len(line) - len(ast.literal_eval(line))


def add(line):
    return 2 + line.count('"') + line.count('\\')


if __name__ == '__main__':
    print()
    main()
