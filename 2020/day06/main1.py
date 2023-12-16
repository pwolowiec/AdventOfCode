from my_tools import *


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    groups = '\n'.join(lines).split('\n\n')

    total = 0
    for group in groups:
        s = set()
        for line in group:
            line = line.strip()
            for c in line:
                s.add(c)
        # print(len(s), s)
        total += len(s)

    print()
    print(total)


if __name__ == '__main__':
    print()
    main()
