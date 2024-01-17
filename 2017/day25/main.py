from my_tools import *


def main():
    # blocks = get_blocks_of_lines('example.txt')
    blocks = get_blocks_of_lines('input.txt')

    state = blocks[0][0][-2]
    no_of_steps = extract_numbers(blocks[0][1])[0]

    instructions = parse_instructions(blocks)

    tape = {i: 0 for i in range(-no_of_steps, no_of_steps + 1)}
    cursor = 0

    for _ in range(no_of_steps):
        value, direction, next_state = instructions[state][tape[cursor]]
        tape[cursor] = value
        cursor += direction
        state = next_state
    print(sum(tape.values()))


def parse_instructions(blocks):
    instructions = dict()
    for block in blocks[1:]:
        state = block[0][-2]
        instructions[state] = dict()
        for i in [0, 1]:
            value = extract_numbers(block[1 + 4 * i + 1])[0]
            if 'left' in block[1 + 4 * i + 2]:
                direction = -1
            else:
                direction = 1
            next_state = block[1 + 4 * i + 3][-2]
            instructions[state][i] = (value, direction, next_state)
    return instructions


if __name__ == '__main__':
    print()
    main()
