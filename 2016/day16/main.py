from my_tools import *


def p(data):
    print(''.join(str(item) for item in data))


def main():
    # lines, length = get_lines('example.txt'), 20
    # lines, length = get_lines('input.txt'), 272
    lines, length = get_lines('input.txt'), 35651584

    data = list(map(int, lines[0]))

    p(data)
    while len(data) < length:
        data2 = list(map(lambda x: 1 - x, reversed(data)))
        data = data + [0] + data2
        p(data)

    data = data[:length]
    p(data)

    while len(data) % 2 == 0:
        data2 = []
        for i in range(0, len(data), 2):
            data2.append(int(data[i] == data[i + 1]))
        data = data2
        p(data)


if __name__ == '__main__':
    print()
    main()
