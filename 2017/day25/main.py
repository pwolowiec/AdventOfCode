from my_tools import *


def main():
    lines = get_lines('example.txt')
    # lines = get_lines('input.txt')

    for line in lines:
        print(line)


if __name__ == '__main__':
    print()
    main()
