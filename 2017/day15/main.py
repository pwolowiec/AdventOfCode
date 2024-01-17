import time

from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    mul_a, mul_b, gen_mod = 16807, 48271, 2147483647
    check_mod = pow(2, 16)

    init_a = extract_numbers(lines[0])[0]
    init_b = extract_numbers(lines[1])[0]

    # aa, bb = part1(gen_mod, init_a, init_b, mul_a, mul_b)
    aa, bb = part2(gen_mod, init_a, init_b, mul_a, mul_b)

    total = 0
    for a, b in zip(aa, bb):
        if a % check_mod == b % check_mod:
            total += 1
    print(total)


def part1(gen_mod, init_a, init_b, mul_a, mul_b):
    n1 = 40000000
    aa = generate_numbers1(init_a, mul_a, gen_mod, n1)
    bb = generate_numbers1(init_b, mul_b, gen_mod, n1)
    return aa, bb


def part2(gen_mod, init_a, init_b, mul_a, mul_b):
    n2 = 5000000
    aa = generate_numbers2(init_a, mul_a, gen_mod, n2, 4)
    bb = generate_numbers2(init_b, mul_b, gen_mod, n2, 8)
    return aa, bb


def generate_numbers1(init_a, mul_a, gen_mod, n):
    a = init_a
    for _ in range(n):
        a = (a * mul_a) % gen_mod
        yield a


def generate_numbers2(init_a, mul_a, gen_mod, n, m):
    a = init_a
    for _ in range(n):
        a = (a * mul_a) % gen_mod
        while a % m != 0:
            a = (a * mul_a) % gen_mod
        yield a


if __name__ == '__main__':
    print()
    main()
