from copy import copy

from my_tools import *


def main():
    # lines = get_lines('example.txt')
    # lines = get_lines('example2.txt')
    lines = get_lines('input.txt')

    instructions = list(map(extract_instruction, lines))

    print(part1(instructions))
    print(part2(instructions))


def part1(instructions):
    registers = extract_registers(instructions)
    value = get_value_function(registers)

    last_sound = 0
    index = 0
    while index < len(instructions):
        instruction, x, y = instructions[index]

        if instruction == 'snd':
            last_sound = value(x)
        elif instruction == 'set':
            registers[x] = value(y)
        elif instruction == 'add':
            registers[x] += value(y)
        elif instruction == 'mul':
            registers[x] *= value(y)
        elif instruction == 'mod':
            registers[x] %= value(y)
        elif instruction == 'rcv':
            if value(x) != 0:
                return last_sound
        elif instruction == 'jgz':
            if value(x) > 0:
                index += value(y) - 1

        index += 1


def part2(instructions):
    registers = extract_registers(instructions)
    registers = [copy(registers), copy(registers)]
    registers[0]['p'] = 0
    registers[1]['p'] = 1

    queue = [[], []]
    queue_count = [0, 0]
    index = [0, 0]
    turn = 0
    while True:
        instruction, x, y = instructions[index[turn]]
        value = get_value_function(registers[turn])

        if instruction == 'snd':
            queue[1 - turn].append(value(x))
            queue_count[turn] += 1
        elif instruction == 'set':
            registers[turn][x] = value(y)
        elif instruction == 'add':
            registers[turn][x] += value(y)
        elif instruction == 'mul':
            registers[turn][x] *= value(y)
        elif instruction == 'mod':
            registers[turn][x] %= value(y)
        elif instruction == 'rcv':
            if queue[turn]:
                registers[turn][x] = queue[turn].pop(0)
            elif queue[1 - turn]:
                turn = 1 - turn
                continue
            else:
                return queue_count[1]
        elif instruction == 'jgz':
            if value(x) > 0:
                index[turn] += value(y)
                continue

        index[turn] += 1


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
