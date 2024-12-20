from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    print(part1(lines))
    print(part2(lines))


def part1(lines):
    safe_count = 0
    for line in lines:
        numbers = list(map(int, line.split()))
        if numbers_are_safe(numbers):
            safe_count += 1
    return safe_count


def part2(lines):
    safe_count = 0
    for line in lines:
        numbers = list(map(int, line.split()))
        for i in range(len(numbers)):
            if numbers_are_safe(numbers[:i]+numbers[i+1:]):
                safe_count += 1
                break
    return safe_count


def numbers_are_safe(numbers):
    if numbers[0] > numbers[1]:
        numbers = list(reversed(numbers))
    return numbers_are_similar(numbers)

def numbers_are_similar(numbers):
    for a, b in zip(numbers[:-1], numbers[1:]):
        if b - a < 1 or b - a > 3:
            return False
    return True


if __name__ == '__main__':
    print()
    main()
