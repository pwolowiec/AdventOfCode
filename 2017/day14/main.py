from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    prefix = lines[0]

    hashes = []
    for i in range(128):
        h = knot_hash(prefix + '-' + str(i))
        b = hex_to_bin(h)
        hashes.append(b)

    print(part1(hashes))
    print(part2(hashes))


def part1(hashes):
    return sum(x.count('1') for x in hashes)


def part2(hashes):
    grid = OldGrid(hashes)
    grid.add_border(0)

    visited = set()
    group_count = 0

    for coords, value in grid.get_all_items():
        if value == '1' and coords not in visited:
            group_count += 1
            queue = [coords]
            while queue:
                coords = queue.pop(0)
                if coords in visited:
                    continue
                visited.add(coords)
                for neighbour in coords.four_neighbours():
                    if grid.value(neighbour) == '1':
                        queue.append(neighbour)

    return group_count


def hex_to_bin(h):
    return ''.join([f'{int(x, 16):04b}' for x in h])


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
