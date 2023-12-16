from my_tools import *


def extract_instructions(lines):
    instructions = set()
    for line in lines:
        expression, output = line.split(' -> ')
        if 'AND' in expression:
            left, right = expression.split(' AND ')
            instruction = (output, 'AND', left, right)
        elif 'OR' in expression:
            left, right = expression.split(' OR ')
            instruction = (output, 'OR', left, right)
        elif 'LSHIFT' in expression:
            left, right = expression.split(' LSHIFT ')
            instruction = (output, 'LSHIFT', left, right)
        elif 'RSHIFT' in expression:
            left, right = expression.split(' RSHIFT ')
            instruction = (output, 'RSHIFT', left, right)
        elif 'NOT' in expression:
            left, right = expression.split('NOT ')
            instruction = (output, 'NOT', right, '0')
        else:
            instruction = (output, 'ASSIGN', expression, '0')
        instructions.add(instruction)
    return instructions


def main():
    # lines = get_lines('example.txt')
    # lines = get_lines('input.txt')
    lines = get_lines('input2.txt')

    int16 = lambda x: int(x) & 0xFFFF

    instructions = extract_instructions(lines)

    wires = dict()
    for out, op, a, b in instructions:
        if a.isnumeric():
            wires[a] = int16(a)
        if b.isnumeric():
            wires[b] = int16(b)

    while instructions:
        for instruction in instructions:
            out, op, a, b = instruction
            if a in wires and b in wires:
                a, b = wires[a], wires[b]
                if op == 'AND':
                    value = a & b
                elif op == 'OR':
                    value = a | b
                elif op == 'LSHIFT':
                    value = a << b
                elif op == 'RSHIFT':
                    value = a >> b
                elif op == 'NOT':
                    value = ~a
                else:
                    value = a

                wires[out] = int16(value)
                instructions.remove(instruction)
                break

    # for wire in wires:
    #     print(wire, wires[wire])
    print(wires['a'])


if __name__ == '__main__':
    print()
    main()
