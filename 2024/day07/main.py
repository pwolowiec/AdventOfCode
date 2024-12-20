from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    part1, part2 = 0, 0
    for line in lines:
        numbers = extract_numbers(line)
        test_value, numbers = numbers[0], numbers[1:]
        if test_value in all_results1(numbers):
            part1 += test_value
        if test_value in all_results2(numbers):
            part2 += test_value

    print(part1)
    print(part2)


def all_results1(numbers):
    if len(numbers) == 1:
        return numbers
    results = []
    for result in all_results1(numbers[:-1]):
        results.append(result + numbers[-1])
        results.append(result * numbers[-1])
    return results


def all_results2(numbers):
    if len(numbers) == 1:
        return numbers
    results = []
    for result in all_results2(numbers[:-1]):
        results.append(result + numbers[-1])
        results.append(result * numbers[-1])
        results.append(int(str(result) + str(numbers[-1])))
    return results


if __name__ == '__main__':
    print()
    main()
