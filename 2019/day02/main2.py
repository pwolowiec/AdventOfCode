from copy import copy

from my_tools import *


def main():
    lines = get_lines('input.txt')

    numbers = list(map(int, lines[0].split(',')))

    desired_answer = 19690720

    for noun in range(100):
        for verb in range(100):
            if run_instructions(copy(numbers), noun, verb) == desired_answer:
                print(100 * noun + verb)


def run_instructions(numbers, noun, verb):
    numbers[1] = noun
    numbers[2] = verb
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
    return numbers[0]


if __name__ == '__main__':
    print()
    main()
