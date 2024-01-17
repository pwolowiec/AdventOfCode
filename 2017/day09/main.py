from my_tools import *


def main():
    lines = get_lines('example.txt')
    # lines = get_lines('input.txt')

    for line in lines:
        print(part1(line))


def part1(line):
    score = 0
    garbage_count = 0
    open_groups = 0
    is_garbage = False
    skip = False
    for i in range(len(line)):
        char = line[i]
        if skip:
            skip = False
        elif char == '!':
            skip = True
        elif is_garbage:
            if char == '>':
                is_garbage = False
            else:
                garbage_count += 1
        elif char == '<':
            is_garbage = True
        elif char == '{':
            open_groups += 1
            score += open_groups
        elif char == '}':
            open_groups -= 1

    return score, garbage_count


if __name__ == '__main__':
    print()
    main()
