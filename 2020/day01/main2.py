from my_tools import *


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    numbers = list(map(int, lines))
    numbers.sort()

    for number1 in numbers:
        for number2 in numbers:
            if number1 == number2:
                continue
            number3 = 2020 - number1 - number2
            if number3 in numbers:
                print(number1 * number2 * number3)
                break


if __name__ == '__main__':
    print()
    main()
