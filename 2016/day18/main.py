from my_tools import *


def main():
    # lines, rows = get_lines('example.txt'), 10
    # lines, rows = get_lines('input.txt'), 40
    lines, rows = get_lines('input.txt'), 400000

    line = '.' + lines[0] + '.'

    total = 0
    for i in range(rows):
        total += line.count('.') - 2
        # print(line[1:-1])

        new_line = '.'
        for j in range(1, len(line) - 1):
            if line[j - 1] != line[j + 1]:
                new_line += '^'
            else:
                new_line += '.'
        new_line += '.'
        line = new_line

    print(total)


if __name__ == '__main__':
    print()
    main()
