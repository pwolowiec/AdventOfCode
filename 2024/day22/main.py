from my_tools import *


def main():
    # lines = get_lines('example.txt')
    # lines = get_lines('example2.txt')
    lines = get_lines('input.txt')

    lines = list(map(int, lines))

    # print(sum(map(part1, lines)))
    print(part2(lines))


def part1(number, steps=2000):
    for i in range(steps):
        number = step(number)
    return number


def part2(numbers):
    totals = defaultdict(int)
    for number in numbers:
        for k, v in scores(number).items():
            totals[k] += v
    return max(totals.values())


def scores(number, steps=2000):
    price = number % 10
    prices = []
    changes = []
    for _ in range(steps):
        number = step(number)
        new_price = number % 10
        changes.append(new_price - price)
        prices.append(new_price)
        price = new_price

    s = dict()
    for i in range(3, len(prices)):
        index = (changes[i - 3], changes[i - 2], changes[i - 1], changes[i])
        if index not in s:
            s[index] = prices[i]
    return s


def step(number):
    functions = [
        lambda x: x * 64,
        lambda x: x // 32,
        lambda x: x * 2048
    ]
    for function in functions:
        result = function(number)
        number ^= result
        number %= 16777216
    return number


if __name__ == '__main__':
    print()
    main()
