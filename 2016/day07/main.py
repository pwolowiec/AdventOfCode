from my_tools import *


def main():
    # lines = get_lines('example.txt')
    # lines = get_lines('example2.txt')
    lines = get_lines('input.txt')

    # print(part1(lines))
    print(part2(lines))


def part1(lines):
    return sum(is_part1_valid(line) for line in lines)


def part2(lines):
    return sum(is_part2_valid(line) for line in lines)


def is_part1_valid(line):
    inside, outside = parse_line(line)

    if any(has_abba(text) for text in inside):
        return False
    if any(has_abba(text) for text in outside):
        return True

    return False


def parse_line(line):
    outside, inside = [], []
    while ']' in line:
        left = line.find('[')
        right = line.find(']')
        outside.append(line[:left])
        inside.append(line[left + 1:right])
        line = line[right + 1:]
    outside.append(line)
    return inside, outside


def has_abba(text):
    for i in range(len(text) - 3):
        letters = text[i:i + 4]
        if letters[0] == letters[3] and letters[1] == letters[2] and letters[0] != letters[1]:
            return True
    return False


def is_part2_valid(line):
    inside, outside = parse_line(line)
    inside = '#'.join(inside)
    outside = '_'.join(outside)

    for i in range(len(outside) - 2):
        letters = outside[i:i+3]
        if letters[0] == letters[2] and letters[0] != letters[1]:
            bab = letters[1] + letters[0] + letters[1]
            if bab in inside:
                return True
    return False



if __name__ == '__main__':
    print()
    main()
