import math

from my_tools import *


def main():
    # blocks = get_blocks_of_lines('example.txt')
    blocks = get_blocks_of_lines('input.txt')

    print(part1(blocks))
    print(part2(blocks))


def part1(blocks):
    _, seeds = blocks[0][0].split(': ')
    seeds = list(map(int, seeds.split(' ')))
    maps = []
    for block in blocks[1:]:
        m = []
        for line in block[1:]:
            a, b, c = list(map(int, line.split(' ')))
            m.append((b, c, a - b))
        maps.append(m)
    best = math.inf
    for value in seeds:
        for rules in maps:
            for start, length, modifier in rules:
                if start <= value < start + length:
                    value += modifier
                    break
        best = min(best, value)
    return best


def part2(blocks):
    _, seeds = blocks[0][0].split(': ')
    seeds = list(map(int, seeds.split(' ')))
    seeds = [seeds[i:i + 2] for i in range(0, len(seeds), 2)]

    maps = []
    for block in blocks[1:]:
        m = []
        for line in block[1:]:
            a, b, c = list(map(int, line.split(' ')))
            m.append((a, c, b - a))
        maps.append(m)
    maps.reverse()

    for i in integers_from(0):
        value = i
        for rules in maps:
            for start, length, modifier in rules:
                if start <= value < start + length:
                    value += modifier
                    break
        for s in seeds:
            if s[0] <= value < s[0] + s[1]:
                return i


if __name__ == '__main__':
    print()
    main()
