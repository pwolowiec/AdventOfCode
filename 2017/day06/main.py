from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    numbers = extract_numbers(lines[0])

    print(parts12(numbers))


def parts12(numbers):
    seen = dict()
    for i in integers_from(0):
        t = tuple(numbers)
        if t in seen:
            return i, i - seen[t]
        seen[t] = i

        m = max(numbers)
        index = numbers.index(m)
        x = numbers[index]
        numbers[index] = 0
        for j in range(x):
            numbers[(index + 1 + j) % len(numbers)] += 1


if __name__ == '__main__':
    print()
    main()
