from my_tools import *


def main():
    # lines = get_lines('example.txt')
    # lines = get_lines('input.txt')
    lines = get_lines('input2.txt')

    discs = list(parse_input(lines))

    for disc in discs:
        print(disc)
    print()

    for i, disc in enumerate(discs):
        disc[1] += i + 1
        disc[1] %= disc[0]

    for disc in discs:
        print(f'x + {disc[1]} = 0 mod {disc[0]}')
    print()

    equations = []
    for disc in discs:
        a = (disc[0] - disc[1]) % disc[0]
        equations.append([a, disc[0]])

    for equation in equations:
        print(f'x = {equation[0]} mod {equation[1]}')
    print()

    print(the_chinese_remainder_theorem(equations))


def the_chinese_remainder_theorem(equations):
    m = math.lcm(*[equation[1] for equation in equations])
    xs = []
    for equation in equations:
        k = m // equation[1]
        s = pow(k, -1, equation[1])

        print(f'{k} * {s} = 1 mod {equation[1]}')

        xs.append(k * s * equation[0])
    print()
    for x in xs:
        print(x)
    print()
    x = sum(xs) % m
    return x


def parse_input(lines):
    for line in lines:
        numbers = extract_numbers(line)
        yield [numbers[1], numbers[3]]


if __name__ == '__main__':
    print()
    main()
