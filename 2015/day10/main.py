from my_tools import *


def apply(line):
    new_line = ""
    prev_c = None
    counter = 0
    for c in line:
        if c == prev_c:
            counter += 1
        else:
            if counter > 0:
                new_line += str(counter) + prev_c
            counter = 1
        prev_c = c
    new_line += str(counter) + prev_c
    return new_line


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    for line in lines:
        print(len(line))
        for _ in range(50):
            line = apply(line)
            print(len(line))


if __name__ == '__main__':
    print()
    main()
