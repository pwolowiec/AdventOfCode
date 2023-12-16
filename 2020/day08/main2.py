from my_tools import *


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    instructions = []

    for line in lines:
        ins, value = line.split(' ')
        value = int(value)
        instructions.append((ins, value))

    for index, (instruction, value) in enumerate(instructions):
        if instruction == 'nop':
            instructions[index] = ('jmp', value)
        elif instruction == 'jmp':
            instructions[index] = ('nop', value)
        if does_terminate(instructions):
            break
        instructions[index] = (instruction, value)

    acc = 0
    index = 0
    while index < len(instructions):
        ins, value = instructions[index]
        if ins == 'nop':
            index += 1
        elif ins == 'acc':
            acc += value
            index += 1
        else:
            index += value

    print(acc)


def does_terminate(instructions):
    index = 0
    visited = [False for _ in instructions]
    while index < len(instructions):
        if visited[index]:
            return False
        visited[index] = True
        ins, value = instructions[index]
        if ins == 'jmp':
            index += value
        else:
            index += 1
    return True


if __name__ == '__main__':
    print()
    main()
