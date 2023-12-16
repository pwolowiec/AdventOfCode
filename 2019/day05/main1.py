from my_tools import *


def main():
    lines = get_lines('input.txt')

    numbers = list(map(int, lines[0].split(',')))

    print(numbers)

    input = 1

    index = 0
    while index < len(numbers):
        number = numbers[index]
        opcode = number % 100
        mode1 = (number // 100) % 10
        mode2 = (number // 1000) % 10
        mode3 = (number // 10000) % 10

        if opcode == 1:
            a1 = numbers[index + 1]
            a2 = numbers[index + 2]
            a3 = numbers[index + 3]
            index += 4

            if mode1 == 0:
                a1 = numbers[a1]
            if mode2 == 0:
                a2 = numbers[a2]
            if mode3 == 0:
                numbers[a3] = a1 + a2

        elif opcode == 2:
            a1 = numbers[index + 1]
            a2 = numbers[index + 2]
            a3 = numbers[index + 3]
            index += 4

            if mode1 == 0:
                a1 = numbers[a1]
            if mode2 == 0:
                a2 = numbers[a2]
            if mode3 == 0:
                numbers[a3] = a1 * a2

        elif opcode == 3:
            a1 = numbers[index + 1]
            index += 2

            numbers[a1] = input
        elif opcode == 4:
            a1 = numbers[index + 1]
            index += 2

            print(numbers[a1])
        elif opcode == 99:
            break


if __name__ == '__main__':
    print()
    main()
