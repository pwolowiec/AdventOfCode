from my_tools import *


class LinearCongruentialFunction:
    def __init__(self, a, b, p):
        self.a = a % p
        self.b = b % p
        self.p = p

    def apply(self, x):
        return (self.a * x + self.b) % self.p

    def __mul__(self, other):
        return LinearCongruentialFunction(self.a * other.a, self.b * other.a + other.b, self.p)

    def get_inverse(self):
        inverse_a = fast_pow(self.a, self.p - 2, self.p) % self.p
        return LinearCongruentialFunction(inverse_a, -inverse_a * self.b, self.p)


def get_reverse_func(p):
    return LinearCongruentialFunction(-1, -1, p)


def get_cut_func(n, p):
    return LinearCongruentialFunction(1, -n, p)


def get_deal_func(n, p):
    return LinearCongruentialFunction(n, 0, p)


def get_shuffle(lines, p):
    func = LinearCongruentialFunction(1, 0, p)

    for line in lines:
        if line == 'deal into new stack':
            func *= get_reverse_func(p)
        elif line.startswith('cut '):
            func *= get_cut_func(int(line[4:]), p)
        elif line.startswith('deal'):
            func *= get_deal_func(int(line[20:]), p)

    return func


def main():
    lines = get_lines('input.txt')
    no_of_cards = 119315717514047
    times = 101741582076661
    position = 2020

    shuffle = get_shuffle(lines, no_of_cards)
    times_shuffle = fast_pow(shuffle, times)
    inverse_shuffle = times_shuffle.get_inverse()

    print(inverse_shuffle.apply(position))


if __name__ == '__main__':
    print()
    main()
