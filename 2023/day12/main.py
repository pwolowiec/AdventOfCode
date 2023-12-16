from functools import lru_cache

from my_tools import *
import re


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    # repeat = 1
    repeat = 5

    s = 0
    for i, line in enumerate(lines):
        p = process_line(line, repeat)
        s += p
        print(i, p)
    print(s)


def process_line(line, repeat):
    sequence, numbers = line.split(' ')
    numbers = tuple(map(int, numbers.split(',')))
    sequence += '?'
    sequence *= repeat
    sequence = sequence[:-1] + '.'

    while '..' in sequence:
        sequence = sequence.replace('..', '.')

    numbers *= repeat

    return evaluate(sequence, numbers)


@lru_cache
def evaluate(sequence, numbers):
    not_empty_length = len(sequence) - sequence.count('.')
    full_count = sequence.count('#')
    sum_of_numbers = sum(numbers)

    if sum_of_numbers == 0:
        if full_count == 0:
            return 1
        else:
            return 0
    if not_empty_length < sum_of_numbers:
        return 0
    if len(sequence) < sum_of_numbers + len(numbers) - 1:
        return 0

    if sequence[0] == '.':
        return evaluate(sequence[1:], numbers)
    if sequence[0] == '#':
        if len(numbers) == 0:
            return 0
        if '.' in sequence[:numbers[0]]:
            return 0
        elif sequence[numbers[0]] == '#':
            return 0
        else:
            return evaluate(sequence[numbers[0] + 1:], numbers[1:])

    return (evaluate(sequence[1:], numbers) +
            evaluate('#' + sequence[1:], numbers))


def score(sequence, numbers):
    x = [len(match.group()) for match in re.finditer('#+', sequence)]
    if x == numbers:
        return 1
    return 0


if __name__ == '__main__':
    print()
    main()
