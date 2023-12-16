from my_tools import *


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    instructions = []

    for line in lines:
        ins, value = line.split(' ')
        value = int(value)
        instructions.append((ins, value))

    acc = 0
    index = 0

    visited = [False for _ in instructions]

    while not visited[index]:
        visited[index] = True
        ins, value = instructions[index]
        if ins == 'nop':
            index += 1
        elif ins == 'acc':
            acc += value
            index += 1
        else:
            index += value

    print(acc)


if __name__ == '__main__':
    print()
    main()
