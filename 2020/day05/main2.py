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

    id_list = []
    for line in lines:
        id_list.append(get_seat_id(line))

    id_list.sort()
    for i in range(id_list[0], id_list[-1] + 1):
        if i not in id_list:
            print(i)


if __name__ == '__main__':
    print()
    main()
