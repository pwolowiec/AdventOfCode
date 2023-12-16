from my_tools import *


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    tree_count = 0

    width = len(lines[0])
    x = 0
    delta = 3
    for line in lines:
        if line[x] == '#':
            tree_count += 1

        x += delta
        x %= width

    print(tree_count)


if __name__ == '__main__':
    print()
    main()
