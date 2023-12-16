from my_tools import *


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    groups = '\n'.join(lines).split('\n\n')

    total = 0
    for group in groups:
        group = group.split('\n')
        ss = set(list('abcdefghijklmnopqrstuvwxyz'))
        for line in group:
            s = set(line)
            ss &= s
        # print(len(ss), ss)
        total += len(ss)

    print()
    print(total)


if __name__ == '__main__':
    print()
    main()
