from my_tools import *


def is_valid(numbers, value):
    for i, a in enumerate(numbers):
        for b in numbers[i + 1:]:
            if a + b == value:
                return True
    return False


def main():
    # lines, size = get_input('example.txt'), 5
    lines, size = get_lines('input.txt'), 25

    numbers = [int(x) for x in lines]

    for index in range(size, len(numbers)):
        if not is_valid(numbers[index - size:index], numbers[index]):
            print(numbers[index])
            break


if __name__ == '__main__':
    print()
    main()
