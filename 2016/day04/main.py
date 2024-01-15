import re

from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    print(part1(lines))
    print()
    part2(lines)


def part1(lines):
    total = 0
    for line in lines:
        text, number, checksum = extract_info(line)
        if get_checksum(text) == checksum:
            total += number
    return total


def extract_info(line):
    match = list(re.finditer('[0-9]+', line))[0]
    text = line[:match.start()]
    number = int(match.group())
    checksum = line[-6:-1]
    return text, number, checksum


def get_checksum(text):
    text = list(text.replace('-', ''))
    letters = set(text)
    letter_count = {c: text.count(c) for c in letters}
    order = sorted(list(letter_count.items()), key=lambda x: (-x[1], x[0]))
    return ''.join([x[0] for x in order[:5]])


def part2(lines):
    for line in lines:
        text, number, checksum = extract_info(line)
        if get_checksum(text) == checksum:
            print(shift(text, number), number)


def shift(text, number):
    answer = ''
    for c in text:
        if c == '-':
            answer += ' '
            continue
        code = ord(c) - ord('a')
        code += number
        code %= 26
        letter = chr(code + ord('a'))
        answer += letter
    return answer



if __name__ == '__main__':
    print()
    main()
