from my_tools import *


def transform(value, subject_no, modulo):
    return (value * subject_no) % modulo


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    modulo = 20201227
    subject_no = 7

    a = int(lines[0])
    b = int(lines[1])

    value = 1
    key = 1
    while value != a:
        value = transform(value, subject_no, modulo)
        key = transform(key, b, modulo)

    print(key)


if __name__ == '__main__':
    print()
    main()
