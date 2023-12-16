from my_tools import *


def main():
    lines = get_lines('input.txt')

    total = 0
    for line in lines:
        x = int(line)
        while x > 0:
            x //= 3
            x -= 2
            x = max(x, 0)
            total += x
    print(total)


if __name__ == '__main__':
    print()
    main()
