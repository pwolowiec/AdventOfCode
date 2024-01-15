import math

from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    n = int(lines[0])

    # print(part1(n))
    print(part2(n))


def part1(n):
    next_elf = [(i + 1) % n for i in range(n)]
    elf = 0
    while next_elf[elf] != elf:
        # print(next_elf)
        n = next_elf[elf]
        next_elf[elf] = next_elf[n]
        next_elf[n] = -1
        elf = next_elf[elf]
    return elf + 1


def part2(n):
    next_elf = [(i + 1) % n for i in range(n)]
    elf = 0
    killer = n // 2 - 1
    alive_count = n
    while alive_count > 1:
        dead = next_elf[killer]
        next_elf[killer] = next_elf[dead]
        next_elf[dead] = -1
        alive_count -= 1

        if alive_count % 2 == 0:
            killer = next_elf[killer]

        elf = next_elf[elf]
    return elf + 1


if __name__ == '__main__':
    print()
    main()
