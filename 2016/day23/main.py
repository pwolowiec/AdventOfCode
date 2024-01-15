from my_tools import *


def main():
    # lines = get_lines('example.txt')
    # lines = get_lines('input.txt')
    lines = get_lines('input2.txt')

    # registers = {'a': 0, 'b': 0, 'c': 0, 'd': 0}
    # registers = {'a': 7, 'b': 0, 'c': 1, 'd': 0}
    registers = {'a': 12, 'b': 0, 'c': 1, 'd': 0}

    instructions = list(map(extract_instruction, lines))

    index = 0
    while index < len(instructions):
        # print(registers)
        # for i, instruction in enumerate(instructions):
        #     if i == index:
        #         print('>', i, instruction)
        #     else:
        #         print(' ', i, instruction)
        # print()

        instruction, x, y, z = instructions[index]
        if instruction == 'inc':
            if not x.isnumeric():
                registers[x] += 1
        elif instruction == 'dec':
            if not x.isnumeric():
                registers[x] -= 1
        elif instruction == 'add':
            registers[y] += registers[x]
        elif instruction == 'mul':
            registers[z] += registers[x] * registers[y]

        if x.lstrip("-").isnumeric():
            x = int(x)
        else:
            x = registers[x]

        if instruction == 'cpy':
            if not y.isnumeric():
                registers[y] = x
        elif instruction == 'jnz':
            if x != 0:
                if y.lstrip("-").isnumeric():
                    index += int(y) - 1
                else:
                    index += registers[y] - 1
        elif instruction == 'tgl':
            if index + x < len(instructions):
                i = instructions[index + x]
                if i[0] == 'inc':
                    i[0] = 'dec'
                elif i[2] is None:
                    i[0] = 'inc'
                elif i[0] == 'jnz':
                    i[0] = 'cpy'
                else:
                    i[0] = 'jnz'
                instructions[index + x] = i
        index += 1
    print(registers['a'])


def extract_instruction(line):
    name, line = line[:3], line[4:]
    if name in ['mul']:
        x, y, z = line.split(' ')
        return [name, x, y, z]
    elif name in ['inc', 'dec', 'tgl']:
        return [name, line, None, None]
    x, y = line.split(' ')
    return [name, x, y, None]


if __name__ == '__main__':
    print()
    main()
