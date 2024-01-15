from my_tools import *


def main():
    lines = get_lines('input.txt')

    instructions = list(map(extract_instruction, lines))

    for i in integers_from(0):
        if try_signal(instructions, i, 10):
            print(i)
            break


def try_signal(instructions, a, code_length):
    registers = {'a': a, 'b': 0, 'c': 0, 'd': 0}

    expected = 0

    index = 0
    while index < len(instructions):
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
        elif instruction == 'out':
            if x != expected:
                return False
            expected = 1 - expected
            code_length -= 1
            if code_length == 0:
                return True
        index += 1


def extract_instruction(line):
    name, line = line[:3], line[4:]
    if name in ['mul']:
        x, y, z = line.split(' ')
        return [name, x, y, z]
    elif name in ['inc', 'dec', 'tgl', 'out']:
        return [name, line, None, None]
    x, y = line.split(' ')
    return [name, x, y, None]


if __name__ == '__main__':
    print()
    main()
