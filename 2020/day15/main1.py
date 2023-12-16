from my_tools import *


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    # stop = 2020
    stop = 30000000

    for line in lines:
        numbers = list(map(int, line.split(',')))

        last_spoken = {n: i + 1 for i, n in enumerate(numbers[:-1])}
        previous_number = numbers[-1]

        for i in range(len(numbers) + 1, stop + 1):
            if previous_number in last_spoken:
                number = i - 1 - last_spoken[previous_number]
            else:
                number = 0
            last_spoken[previous_number] = i - 1
            previous_number = number

        print(previous_number)


if __name__ == '__main__':
    print()
    main()
