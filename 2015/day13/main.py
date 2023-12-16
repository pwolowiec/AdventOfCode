import itertools

from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    people, values = extract_data(lines)

    print(part1(people, values))
    print(part2(people, values))


def part1(people, values):
    best = 0
    for p in itertools.permutations(people):
        value = 0
        for a, b in zip(p, p[1:] + p[:1]):
            value += values[a, b] + values[b, a]
        best = max(best, value)
    return best


def part2(people, values):
    best = 0
    for p in itertools.permutations(people):
        value = 0
        for a, b in zip(p, p[1:]):
            value += values[a, b] + values[b, a]
        best = max(best, value)
    return best


def extract_data(lines):
    people = set()
    values = dict()
    for line in lines:
        line = line[:-1]
        a, line = line.split(' would ')
        line, b = line.split(' happiness units by sitting next to ')
        verb, amount = line.split()
        if verb == 'gain':
            value = int(amount)
        else:
            value = -int(amount)

        people.add(a)
        people.add(b)
        values[(a, b)] = value
    return people, values


if __name__ == '__main__':
    print()
    main()
