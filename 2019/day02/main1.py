from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    for line in lines:
        numbers = list(map(int, line.split(',')))
        numbers[1] = 12
        numbers[2] = 2
        index = 0
        while numbers[index] != 99:
            code = numbers[index]
            index1 = numbers[index + 1]
            index2 = numbers[index + 2]
            index3 = numbers[index + 3]

            if code == 1:
                numbers[index3] = numbers[index1] + numbers[index2]
            else:
                numbers[index3] = numbers[index1] * numbers[index2]

            index += 4

        print(numbers)


if __name__ == '__main__':
    print()
    main()
