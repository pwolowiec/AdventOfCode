def main():
    # lines, days = get_input('example.txt'), 18
    # lines, days = get_input('example.txt'), 80
    lines, days = get_input('input.txt'), 80

    for line in lines:
        print(line)
    print()
    print()

    numbers = [int(x) for x in lines[0].split(',')]

    print(numbers)
    for d in range(days):
        new_numbers = []
        for i in range(len(numbers)):
            if numbers[i] > 0:
                new_numbers.append(numbers[i] - 1)
            else:
                new_numbers.append(6)
                new_numbers.append(8)
        numbers = new_numbers
        print(d+1, numbers)

    print(len(numbers))


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
