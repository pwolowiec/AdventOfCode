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
    invalid_number = 0

    for index in range(size, len(numbers)):
        if not is_valid(numbers[index - size:index], numbers[index]):
            invalid_number = numbers[index]
            break

    total, range_end, range_start = 0, 0, 0
    while total != invalid_number:
        if total < invalid_number:
            total += numbers[range_end]
            range_end += 1
        elif total > invalid_number:
            total -= numbers[range_start]
            range_start += 1

    small = min(numbers[range_start:range_end])
    big = max(numbers[range_start:range_end])
    print(small, big, small+big)


if __name__ == '__main__':
    print()
    main()
