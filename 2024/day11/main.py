from functools import lru_cache

from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    numbers = extract_numbers(lines[0])

    # print(total(numbers, 25))
    print(total(numbers, 75))


def total(numbers, iterations):
    dd = defaultdict(lambda: 0)
    for number in numbers:
        dd[number] += 1

    step_size = 5

    for _ in range(iterations // step_size):
        dd2 = defaultdict(lambda: 0)
        for number, v1 in dd.items():
            for key, v2 in blink(number, step_size).items():
                dd2[key] += v1 * v2
        dd = dd2

    return sum(dd.values())


@lru_cache
def blink(number, iterations):
    if iterations == 0:
        return {number: 1}
    if number == 0:
        return blink(1, iterations - 1)
    if len(str(number)) % 2 == 1:
        return blink(number * 2024, iterations - 1)

    s = str(number)
    l = len(s)
    b1 = blink(int(s[:l // 2]), iterations - 1)
    b2 = blink(int(s[l // 2:]), iterations - 1)
    dd = defaultdict(lambda: 0)
    for k, v in b1.items():
        dd[k] += v
    for k, v in b2.items():
        dd[k] += v
    return dd


if __name__ == '__main__':
    print()
    main()
