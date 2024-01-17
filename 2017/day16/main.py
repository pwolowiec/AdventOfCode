from my_tools import *


def main():
    # lines, n = get_lines('example.txt'), 5
    lines, n = get_lines('input.txt'), 16

    lines = lines[0].split(',')

    letters = ''.join([chr(ord('a') + i) for i in range(n)])

    # print(part1(letters, lines))
    print(part2(letters, lines))


def part2(letters, lines):
    n = 1000000000

    cycle_length = play_cycle(letters, lines)
    for _ in range(n % cycle_length):
        letters = play_round(letters, lines)
    return letters


def play_cycle(init_letters, lines):
    letters = init_letters
    for i in integers_from(1):
        letters = play_round(letters, lines)
        if letters == init_letters:
            return i


def play_round(letters, lines):
    for line in lines:
        letters = play_turn(letters, line)
    return letters


def play_turn(letters, line):
    if line[0] == 's':
        x = int(line[1:])
        letters = letters[-x:] + letters[:-x]
    elif line[0] == 'x':
        x, y = extract_numbers(line)
        letters = swap_letters(letters, x, y)
    elif line[0] == 'p':
        x, y = line[1], line[3]
        letters = swap_letters(letters, letters.index(x), letters.index(y))
    return letters


def swap_letters(letters, x, y):
    x, y = min(x, y), max(x, y)
    return letters[:x] + letters[y] + letters[x + 1:y] + letters[x] + letters[y + 1:]


if __name__ == '__main__':
    print()
    main()
