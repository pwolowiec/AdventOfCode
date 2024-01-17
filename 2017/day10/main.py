from my_tools import *


def main():
    # lines, size = get_lines('example.txt'), 5
    # lines, size = get_lines('example.txt'), 256
    lines, size = get_lines('input.txt'), 256

    for line in lines:
        # print(part1(size, line))
        print(knot_hash(line))


def part1(size, line):
    lengths = extract_numbers(line)
    numbers = play(size, lengths, 1)
    return numbers[0] * numbers[1]


def knot_hash(line):
    suffix = [17, 31, 73, 47, 23]
    rounds = 64

    lengths = [ord(c) for c in line] + suffix
    numbers = play(256, lengths, rounds)
    dense_hash = make_dense_hash(numbers)
    return hex_string(dense_hash)


def play(size, lengths, rounds):
    numbers = list(range(size))
    position = 0
    skip_size = 0
    for _ in range(rounds):
        for length in lengths:
            twist, rest = numbers[:length], numbers[length:]
            numbers = rest + list(reversed(twist))
            numbers = numbers[skip_size:] + numbers[:skip_size]
            position = (position + length + skip_size) % size
            skip_size = (skip_size + 1) % size
    numbers = numbers[-position:] + numbers[:-position]
    return numbers


def make_dense_hash(numbers):
    dense_hash = []
    for i in range(0, len(numbers), 16):
        h = 0
        for j in range(16):
            h ^= numbers[i + j]
        dense_hash.append(h)
    return dense_hash


def hex_string(dense_hash):
    return ''.join([f'{h:02x}' for h in dense_hash])


if __name__ == '__main__':
    print()
    main()
