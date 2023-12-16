from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    instructions = lines[0].split(',')

    print(part1(instructions))
    print(part2(instructions))


def part1(instructions):
    return sum(map(evaluate, instructions))


def evaluate(instruction):
    value = 0
    for c in instruction:
        value += ord(c)
        value *= 17
        value %= 256
    return value


def part2(instructions):
    boxes = [list() for _ in range(256)]
    for instruction in instructions:
        process_instruction(boxes, instruction)

    return sum(map(focusing_power, boxes))


def process_instruction(boxes, instruction):
    if '-' in instruction:
        new_value = False
        label = instruction[:-1]
        value = None
    else:
        new_value = True
        label, value = instruction.split('=')
        value = int(value)
    index = evaluate(label)
    for i, lens in enumerate(boxes[index]):
        if lens[0] == label:
            if new_value:
                boxes[index][i] = (label, value)
            else:
                boxes[index].pop(i)
            return
    if new_value:
        boxes[index].append((label, value))


def focusing_power(box):
    total = 0
    for i, lens in enumerate(box):
        label, value = lens
        total += (evaluate(label) + 1) * value * (i + 1)
    return total


if __name__ == '__main__':
    print()
    main()
