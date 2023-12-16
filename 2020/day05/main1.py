from my_tools import *


def get_seat_id(line):
    line = line.replace('F', '0')
    line = line.replace('B', '1')
    line = line.replace('L', '0')
    line = line.replace('R', '1')

    return int(line, 2)


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    max_id = 0
    for line in lines:
        seat_id = get_seat_id(line)
        max_id = max(max_id, seat_id)

    print()
    print(max_id)


if __name__ == '__main__':
    print()
    main()
