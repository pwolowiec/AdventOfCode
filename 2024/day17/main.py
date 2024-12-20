from queue import Queue

from my_tools import *


def main():
    # blocks = get_blocks_of_lines('example.txt')
    # blocks = get_blocks_of_lines('example2.txt')
    blocks = get_blocks_of_lines('input.txt')
    # 190593311067057 too large

    registers = [extract_numbers(line)[0] for line in blocks[0]]
    program = extract_numbers(blocks[1][0])

    print(part1(program, registers))
    print(part2(program, registers))


def part1(program, registers):
    return ','.join(map(str, run(program, registers)))


def part2(program, registers):
    answers = []
    queue = Queue()
    queue.put([])
    while not queue.empty():
        digits = queue.get()
        modifier = 0
        for digit in digits:
            modifier += digit
            modifier *= 8
        for i in range(0, 8):
            value = i + modifier
            registers[0] = value
            answer = list(run(program, registers))
            if answer == program:
                answers.append(value)
            elif answer == program[-len(answer):]:
                queue.put(digits + [i])
    return min(answers)


def run(program, registers):
    def combo(value):
        nonlocal registers
        if value < 4:
            return value
        if value < 7:
            return registers[value - 4]
        return None

    index = 0

    while index < len(program):
        operand = program[index + 1]
        # name = {
        #     0: "adv",
        #     1: "bxl",
        #     2: "bst",
        #     3: "jnz",
        #     4: "bxc",
        #     5: "out",
        #     6: "bdv",
        #     7: "cdv"
        # }[program[index]]
        # print(f'{name} {operand} {registers}')
        match program[index]:
            case 0:  # adv
                registers[0] //= 2 ** combo(operand)
            case 1:  # bxl
                registers[1] ^= operand
            case 2:  # bst
                registers[1] = combo(operand) % 8
            case 3:  # jnz
                if registers[0] != 0:
                    index = operand - 2
            case 4:  # bxc
                registers[1] ^= registers[2]
            case 5:  # out
                yield combo(operand) % 8
            case 6:  # bdv
                registers[1] = registers[0] // 2 ** combo(operand)
            case 7:  # cdv
                registers[2] = registers[0] // 2 ** combo(operand)
        index += 2


if __name__ == '__main__':
    print()
    main()
