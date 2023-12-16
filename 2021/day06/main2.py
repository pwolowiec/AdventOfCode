def main():
    # lines, days = get_input('example.txt'), 18
    # lines, days = get_input('example.txt'), 80
    # lines, days = get_input('example.txt'), 256
    lines, days = get_input('input.txt'), 256

    original_numbers = [int(x) for x in lines[0].split(',')]
    numbers = [0] * 9

    for n in original_numbers:
        numbers[n] += 1

    # print(numbers)
    for d in range(days):
        new_numbers = [0] * 9
        for i in range(8):
            new_numbers[i] = numbers[i+1]
        new_numbers[6] += numbers[0]
        new_numbers[8] = numbers[0]
        numbers = new_numbers
        # print(d+1, numbers)

    print(sum(numbers))


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
