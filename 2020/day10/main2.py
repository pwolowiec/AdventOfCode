from my_tools import *


def main():
    # lines = get_input('example.txt')
    # lines = get_input('example2.txt')
    lines = get_lines('input.txt')

    numbers = list(map(int, lines))
    numbers.sort()

    final = numbers[-1] + 3
    numbers.append(final)

    ways = [0 for _ in range(final + 1)]

    ways[0] = 1
    if 1 in numbers:
        ways[1] = 1
    if 2 in numbers:
        ways[2] = ways[1] + 1
    for i in range(3, len(ways)):
        if i in numbers:
            ways[i] = sum(ways[i - 3:i])

    print(ways[-1])


if __name__ == '__main__':
    print()
    main()
