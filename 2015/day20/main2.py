from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    goal = int(lines[0])
    no_of_presents_per_house = 11
    no_of_houses_per_elf = 50

    print(part2(goal, no_of_presents_per_house, no_of_houses_per_elf))


def part2(goal, no_of_presents_per_house, no_of_houses_per_elf):
    presents = [0] * goal
    for n in integers_from(1):
        for i in range(1, no_of_houses_per_elf + 1):
            if n * i >= goal:
                break
            presents[n * i] += no_of_presents_per_house * n
        if presents[n] >= goal:
            return n


if __name__ == '__main__':
    print()
    main()
