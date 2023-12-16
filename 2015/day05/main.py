import string
from my_tools import *


def part1(line):
    vowels = 'aeiou'
    pairs = [c+c for c in string.ascii_lowercase]
    evils = ['ab', 'cd', 'pq', 'xy']

    for evil in evils:
        if evil in line:
            return 0

    vowel_count = 0
    for vowel in vowels:
        vowel_count += line.count(vowel)
    if vowel_count < 3:
        return 0

    for pair in pairs:
        if pair in line:
            return 1

    return 0


def part2(line):
    is_naughty = True
    for i, c in enumerate(line[:-2]):
        if line[i+2] == c:
            is_naughty = False
            break
    if is_naughty:
        return 0

    for i, (c0, c1) in enumerate(zip(line, line[1:])):
        c = c0 + c1
        if c in line[i+2:]:
            return 1

    return 0



def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    # print(sum(map(part1, lines)))
    print(sum(map(part2, lines)))


if __name__ == '__main__':
    print()
    main()
