def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    digits = dict()
    digits['0'] = 0
    digits['1'] = 1
    digits['2'] = 2
    digits['-'] = -1
    digits['='] = -2

    reverse_digits = dict(zip(digits.values(), digits.keys()))

    total = 0
    for line in lines:
        number = to_snafu(digits, line)
        total += number
    print(total)
    print()

    answer = ''
    while total > 0:
        x = total % 5
        if x >= 3:
            x -= 5
        total -= x
        total /= 5
        answer = reverse_digits[x] + answer
    print(answer)


def to_snafu(to_snafu_digits, normal_number):
    number = 0
    power = 1
    for i in range(len(normal_number) - 1, -1, -1):
        number += power * to_snafu_digits[normal_number[i]]
        power *= 5
    return number


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
