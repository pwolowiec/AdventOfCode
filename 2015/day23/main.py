from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    # registers = {'a': 0, 'b': 0}
    registers = {'a': 1, 'b': 0}

    i = 0
    while True:
        if i >= len(lines):
            break
        line = lines[i]

        # print(i, registers['a'], registers['b'], line)

        instruction = line[:3]
        parameters = line[4:]
        if instruction == 'hlf':
            registers[parameters] //= 2
        elif instruction == 'tpl':
            registers[parameters] *= 3
        elif instruction == 'inc':
            registers[parameters] += 1
        elif instruction == 'jmp':
            i += int(parameters)
            continue
        elif instruction == 'jie':
            if registers[parameters[0]] % 2 == 0:
                i += int(parameters[3:])
                continue
        elif instruction == 'jio':
            if registers[parameters[0]] == 1:
                i += int(parameters[3:])
                continue
        else:
            break
        i += 1

    print(registers['b'])


if __name__ == '__main__':
    print()
    main()
