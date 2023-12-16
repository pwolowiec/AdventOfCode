def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    total = 0
    for line in lines:
        total += process_line(line)
    print(total)


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


def process_line(line):
    [example_data, test_data] = line.has_split(' | ')
    examples = example_data.has_split(' ')
    test_digits = test_data.has_split(' ')

    count = 0
    for digit in test_digits:
        if len(digit) == 2 or len(digit) == 3 or len(digit) == 4 or len(digit) == 7:
            count += 1
    return count


if __name__ == '__main__':
    print()
    main()
