import random
from functools import lru_cache
from itertools import permutations
from tqdm import tqdm

from my_tools import *


def main():
    # blocks = get_blocks_of_lines('example.txt')
    # blocks = get_blocks_of_lines('example2.txt')
    # blocks = get_blocks_of_lines('example3.txt')
    blocks = get_blocks_of_lines('input.txt')

    values = dict()
    for line in blocks[0]:
        name, value = line.split(': ')
        values[name] = int(value)

    gates = dict()
    for line in blocks[1]:
        inputs, output = line.split(' -> ')
        gates[output] = inputs.split(' ')

    # print(part1(gates, values))
    print(part2(gates, values))


def swap(gates, pair):
    gates[pair[0]], gates[pair[1]] = gates[pair[1]], gates[pair[0]]


def part2(gates, values):
    x_len = sum(1 for v in values if v.startswith('x'))
    y_len = sum(1 for v in values if v.startswith('y'))
    z_len = sum(1 for v in gates if v.startswith('z'))

    gates_count = defaultdict(int)
    for c, (a1, op, b1) in gates.items():
        gates_count[a1] += 1
        gates_count[b1] += 1

    all_gates = set(gates.keys())

    interesting_gates = [
        ('gwh', 'z09'),
        ('wbw', 'wgb'),
        ('rcb', 'z21'),
        ('z39', 'jct'),
    ]

    l = []
    for a, b in interesting_gates:
        l.append(a)
        l.append(b)
    return ','.join(sorted(l))

    # for pair in interesting_gates:
    #     for elem in pair:
    #         all_gates -= {elem}
    # for pair in interesting_gates:
    #     swap(gates, pair)
    # print(test(gates, limit=2 ** 45, tries=10000))
    # # for p in list(combinations(all_gates, 2)):
    # #     swap(gates, p)
    # #     if test(gates, limit=2 ** 40, tries=10):
    # #         print(p)
    # #     swap(gates, p)
    # for pair in interesting_gates:
    #     swap(gates, pair)


def test(gates, limit=(2 ** 45), tries=10000):
    for _ in range(tries):
        x = random.randint(0, limit-1)
        y = random.randint(0, limit-1)
        z = calculate_z_for_xy(x, y, gates)
        if x + y != z:
            # print(f" ! {x} + {y} != {z}")
            return False
    return True


def swap_test(x, y, gates, to_swap):
    for a, b in to_swap:
        gates[a], gates[b] = gates[b], gates[a]
    z = calculate_z_for_xy(x, y, gates)
    for a, b in to_swap:
        gates[a], gates[b] = gates[b], gates[a]
    if x + y == z:
        print(to_swap)


def calculate_z_for_xy(x, y, gates):
    values = defaultdict(int)
    for k, v in {'x': x, 'y': y}.items():
        for i in range(45):
            values[f'{k}{i:02}'] = v % 2
            v //= 2
            i += 1
    return calculate_z(gates, values)


def part1(gates, values):
    return calculate_z(gates, values)


def calculate_z(gates, values):
    @lru_cache
    def get_value(g):
        nonlocal gates, values
        if g in values:
            return values[g]
        if gates[g][1] == 'AND':
            return get_value(gates[g][0]) & get_value(gates[g][2])
        if gates[g][1] == 'OR':
            return get_value(gates[g][0]) | get_value(gates[g][2])
        if gates[g][1] == 'XOR':
            return get_value(gates[g][0]) ^ get_value(gates[g][2])

    try:
        zs = dict()
        for gate in gates:
            if gate.startswith('z'):
                zs[int(gate[1:])] = get_value(gate)
        z = ''.join(str(zs[i]) for i in range(len(zs) - 1, -1, -1))
        z = int(z, 2)
        return z
    except Exception as e:
        return -1


if __name__ == '__main__':
    print()
    main()
