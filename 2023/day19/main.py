from copy import copy

from my_tools import *


def main():
    # blocks = get_blocks_of_lines('example.txt')
    blocks = get_blocks_of_lines('input.txt')

    instructions = get_instructions(blocks[0])

    print(part1(instructions, blocks[1]))
    print(part2(instructions))


def get_instructions(lines):
    instructions = dict()
    for line in lines:
        name, rest = line.split('{')
        rest = rest[:-1]
        rest = rest.split(',')
        checks = []
        for check in rest[:-1]:
            condition, destination = check.split(':')
            letter, is_greater, value = condition[0], condition[1] == '>', int(condition[2:])
            if is_greater:
                min_value, max_value = value + 1, 4000
            else:
                min_value, max_value = 1, value - 1
            checks.append((letter, min_value, max_value, destination))
        last_destination = rest[-1]
        instructions[name] = (checks, last_destination)
    return instructions


def part1(instructions, lines):
    total = 0
    for line in lines:
        part = dict()
        for value in line[1:-1].split(','):
            part[value[0]] = int(value[2:])

        total += process_part1(instructions, 'in', part)
    return total


def process_part1(instructions, current_instruction, part):
    if current_instruction == 'R':
        return 0
    if current_instruction == 'A':
        return sum(part.values())
    checks, last_destination = instructions[current_instruction]
    for letter, min_value, max_value, destination in checks:
        if min_value <= part[letter] <= max_value:
            return process_part1(instructions, destination, part)

    return process_part1(instructions, last_destination, part)


def part2(instructions):
    part = {'x': (1, 4000),
            'm': (1, 4000),
            'a': (1, 4000),
            's': (1, 4000)}

    # for instruction in instructions:
    #     print(instruction, instructions[instruction])
    # print()

    return process_part2(instructions, 'in', part)


def process_part2(instructions, current_instruction, part):
    # print(current_instruction, part)

    for a, b in part.values():
        if a > b:
            return 0

    if current_instruction == 'R':
        return 0
    if current_instruction == 'A':
        total = 1
        for a, b in part.values():
            total *= b - a + 1
        return total

    total = 0
    checks, last_destination = instructions[current_instruction]
    for letter, min_value, max_value, destination in checks:
        p2 = copy(part)
        a, b = p2[letter]
        p2[letter] = (max(a, min_value), min(b, max_value))
        if a < min_value:
            b = min(b, min_value - 1)
        if b > max_value:
            a = max(a, max_value + 1)
        part[letter] = (a, b)
        total += process_part2(instructions, destination, p2)
    total += process_part2(instructions, last_destination, part)
    return total


if __name__ == '__main__':
    print()
    main()
