from my_tools import *


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    numbers = list(map(int, lines))
    numbers.append(0)
    numbers.sort()
    numbers.append(numbers[-1] + 3)

    pairs = list(zip(numbers, numbers[1:]))

    differences = list(map(lambda p: p[1] - p[0], pairs))

    print(differences.count(1) * differences.count(3))


if __name__ == '__main__':
    print()
    main()
