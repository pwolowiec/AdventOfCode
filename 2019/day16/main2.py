from my_tools import *


def main():
    # lines = get_lines('example.txt')  # 24176176, 73745418, 52432133
    lines = get_lines('input.txt')
    input_multiplier = 10000
    times = 100

    line = lines[0] * input_multiplier
    offset = int(line[:7])
    line = line[offset:]
    number = list(map(int, line))
    size = len(number)

    for _ in range(times):
        new_number = [0] * size

        new_number[-1] = number[-1]
        for i in range(size - 2, -1, -1):
            new_number[i] = number[i] + new_number[i + 1]

        for i, digit in enumerate(new_number):
            new_number[i] = abs(digit) % 10

        number = new_number

    print(''.join(list(map(str, number[:8]))))


if __name__ == '__main__':
    print()
    main()
