from my_tools import *


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    numbers = list(map(int, lines))
    numbers.sort()

    for number in numbers:
        other_number = 2020 - number
        if other_number in numbers:
            print(number * other_number)
            break


if __name__ == '__main__':
    print()
    main()
