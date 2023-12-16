from my_tools import *


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    sea = [list(line) for line in lines]

    height = len(sea)
    width = len(sea[0])

    step = 0
    while True:
        # print_sea(sea)
        step += 1
        have_moved = False

        new_sea = [['.' for _x in range(width)] for _y in range(height)]
        for y in range(height):
            for x in range(width):
                if sea[y][x] == 'v':
                    new_sea[y][x] = 'v'
                elif sea[y][x] == '>':
                    new_x = (x + 1) % width
                    if sea[y][new_x] == '.':
                        new_sea[y][new_x] = '>'
                        have_moved = True
                    else:
                        new_sea[y][x] = '>'
        sea = new_sea

        new_sea = [['.' for _x in range(width)] for _y in range(height)]
        for y in range(height):
            for x in range(width):
                if sea[y][x] == '>':
                    new_sea[y][x] = '>'
                elif sea[y][x] == 'v':
                    new_y = (y + 1) % height
                    if sea[new_y][x] == '.':
                        new_sea[new_y][x] = 'v'
                        have_moved = True
                    else:
                        new_sea[y][x] = 'v'
        sea = new_sea

        if not have_moved:
            print(step)
            break


def print_sea(lines):
    for line in lines:
        print(''.join(line))
    print()


if __name__ == '__main__':
    print()
    main()
