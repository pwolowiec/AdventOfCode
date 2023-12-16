from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    print(sum(list(map(lambda x: int(x) // 3 - 2, lines))))


if __name__ == '__main__':
    print()
    main()
