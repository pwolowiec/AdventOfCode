from my_tools import *


def process_lines(lines):
    registers = dict()
    instructions = []
    for line in lines:
        r1, ins, v1, _, r2, comp, v2 = line.split(' ')
        registers[r1] = 0
        registers[r2] = 0
        instructions.append((r1, ins, int(v1), r2, comp+v2))
    return instructions, registers


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    instructions, registers = process_lines(lines)

    m = 0
    for r1, ins, v1, r2, comp in instructions:
        if eval(f'{str(registers[r2])+comp}'):
            if ins == 'inc':
                registers[r1] += v1
            else:
                registers[r1] -= v1
        m = max(m, registers[r1])

    print(max(registers.values()))
    print(m)


if __name__ == '__main__':
    print()
    main()
