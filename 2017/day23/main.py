from copy import copy

from my_tools import *


def main():
    # lines = get_lines('input.txt')
    lines = get_lines('input2.txt')

    instructions = list(map(extract_instruction, lines))

    # print(part1(instructions))
    # print(part2(instructions))
    print(part2plus())


def part1(instructions):
    registers = {chr(ord('a') + i): 0 for i in range(8)}
    value = get_value_function(registers)

    total = 0
    index = 0
    while index < len(instructions):
        instruction, x, y = instructions[index]

        if instruction == 'set':
            registers[x] = value(y)
        elif instruction == 'add':
            registers[x] += value(y)
        elif instruction == 'sub':
            registers[x] -= value(y)
        elif instruction == 'mul':
            registers[x] *= value(y)
            total += 1
        elif instruction == 'jnz':
            if value(x) != 0:
                index += value(y) - 1
        index += 1
    return total


def part2(instructions):
    registers = {chr(ord('a') + i): 0 for i in range(8)}
    registers['a'] = 1
    value = get_value_function(registers)

    total = 0
    index = 0
    while index < len(instructions):
        instruction, x, y = instructions[index]
        print(f'{index:2}  {instruction} {x:1} {y:3} {registers}')

        total += 1
        if total > 1000:
            return

        if instruction == 'set':
            registers[x] = value(y)
        elif instruction == 'add':
            registers[x] += value(y)
        elif instruction == 'sub':
            registers[x] -= value(y)
        elif instruction == 'mul':
            registers[x] *= value(y)
        elif instruction == 'jnz':
            if value(x) != 0:
                index += value(y) - 1
        index += 1
    return registers['h']


def is_prime(n):
    for i in range(2, n):
        if n % i == 0:
            return False
    return True


def part2plus():
    total = 0
    for b in range(108100, 125100 + 1, 17):
        if not is_prime(b):
            total += 1
    return total


def extract_instruction(line):
    name, line = line[:3], line[4:]
    if name in ['snd', 'rcv']:
        return [name, line, None]
    x, y = line.split(' ')
    return [name, x, y]


def extract_registers(instructions):
    registers = dict()
    for instruction in instructions:
        if not is_number(instruction[1]):
            registers[instruction[1]] = 0
    return registers


def get_value_function(registers):
    def f(x):
        if is_number(x):
            return int(x)
        return registers[x]

    return f


if __name__ == '__main__':
    print()
    main()
