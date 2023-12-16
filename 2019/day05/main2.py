from my_tools import *


def main():
    lines = get_lines('input.txt')

    numbers = list(map(int, lines[0].split(',')))

    input = 5

    index = 0
    while index < len(numbers):
        number = numbers[index]
        opcode = number % 100
        modes = [(number // (100 * pow(10, i))) % 10 for i in range(0, 3)]
        modes[2] = 1

        if opcode == 1:
            parameters, index = get_parameters_and_index(numbers, index, modes, 3)

            numbers[parameters[2]] = parameters[0] + parameters[1]

        elif opcode == 2:
            parameters, index = get_parameters_and_index(numbers, index, modes, 3)

            numbers[parameters[2]] = parameters[0] * parameters[1]

        elif opcode == 3:
            parameter = numbers[index + 1]
            index += 2

            numbers[parameter] = input

        elif opcode == 4:
            parameter = numbers[index + 1]
            index += 2

            print(numbers[parameter])

        elif opcode == 5:
            parameters, index = get_parameters_and_index(numbers, index, modes, 2)

            if parameters[0] != 0:
                index = parameters[1]

        elif opcode == 6:
            parameters, index = get_parameters_and_index(numbers, index, modes, 2)

            if parameters[0] == 0:
                index = parameters[1]

        elif opcode == 7:
            parameters, index = get_parameters_and_index(numbers, index, modes, 3)

            numbers[parameters[2]] = int(parameters[0] < parameters[1])

        elif opcode == 8:
            parameters, index = get_parameters_and_index(numbers, index, modes, 3)

            numbers[parameters[2]] = int(parameters[0] == parameters[1])

        elif opcode == 99:
            break


def get_parameters_and_index(numbers, index, modes, number_of_parameters):
    parameters = numbers[index + 1: index + 1 + number_of_parameters]
    for i, parameter in enumerate(parameters):
        if modes[i] == 0:
            parameters[i] = numbers[parameter]
    return parameters, index + 1 + number_of_parameters


if __name__ == '__main__':
    print()
    main()
