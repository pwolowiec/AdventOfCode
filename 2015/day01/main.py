from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    for line in lines:
        print()
        print(line.count('(') - line.count(')'))
        pos = 0
        for i, c in enumerate(line):
            if c == ')':
                pos -= 1
            else:
                pos += 1
            if pos < 0:
                print(i + 1)
                break


if __name__ == '__main__':
    print()
    main()
