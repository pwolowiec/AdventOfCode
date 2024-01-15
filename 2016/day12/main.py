from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    # registers = {'a': 0, 'b': 0, 'c': 0, 'd': 0}
    registers = {'a': 0, 'b': 0, 'c': 1, 'd': 0}

    instructions = list(map(extract_instruction, lines))

    index = 0
    while index < len(instructions):
        instruction, x, y = instructions[index]
        if instruction == 'inc':
            registers[x] += 1
        elif instruction == 'dec':
            registers[x] -= 1

        if x.isnumeric():
            x = int(x)
        else:
            x = registers[x]

        if instruction == 'cpy':
            registers[y] = x
        elif instruction == 'jnz':
            if x != 0:
                index += y - 1
        index += 1
    print(registers['a'])


def extract_instruction(line):
    name, line = line[:3], line[4:]
    if name in ['inc', 'dec']:
        return name, line, None
    x, y = line.split(' ')
    if name == 'cpy':
        return name, x, y
    elif name == 'jnz':
        return name, x, int(y)


if __name__ == '__main__':
    print()
    main()
