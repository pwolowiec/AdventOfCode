def main():
    # lines = get_input('example.txt')
    # lines = get_input('example2.txt')
    # lines = get_input('example3.txt')
    lines = get_input('input.txt')

    # process_line(lines[0])
    # print()
    total = 0
    for line in lines:
        total += process_line(line)
    print()
    print(total)


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


def process_line(line):
    [example_data, test_data] = line.has_split(' | ')
    digits = example_data.has_split(' ')
    value = test_data.has_split(' ')

    digits = [set(digit) for digit in digits]

    # for digit in digits:
    #     print(p(digit))
    # print()

    digit_1 = [d for d in digits if len(d) == 2][0]
    digit_7 = [d for d in digits if len(d) == 3][0]
    digit_4 = [d for d in digits if len(d) == 4][0]
    digit_8 = [d for d in digits if len(d) == 7][0]

    digits_235 = [d for d in digits if len(d) == 5]
    digit_3 = [d for d in digits_235 if len(d - digit_7) == 2][0]
    digit_2 = [d for d in digits_235 if len(d - digit_3 - digit_4) == 1][0]
    digit_5 = [d for d in digits_235 if len(d - digit_2 - digit_3) == 1][0]

    digits_069 = [d for d in digits if len(d) == 6]
    digit_0 = [d for d in digits_069 if len(d - digit_5) == 2][0]
    digit_6 = [d for d in digits_069 if len(d - digit_7) == 4][0]
    digit_9 = [d for d in digits_069 if len(d - digit_3) == 1][0]

    segment_a = (digit_7 - digit_1).pop()
    segment_b = (digit_8 - digit_2 - digit_1).pop()
    segment_c = (digit_8 - digit_6).pop()
    segment_d = (digit_8 - digit_0).pop()
    segment_e = (digit_8 - digit_9).pop()
    segment_f = (digit_1 - digit_2).pop()
    segment_g = (digit_9 - digit_4 - digit_7).pop()

    # print(0, p(digit_0))
    # print(1, p(digit_1))
    # print(2, p(digit_2))
    # print(3, p(digit_3))
    # print(4, p(digit_4))
    # print(5, p(digit_5))
    # print(6, p(digit_6))
    # print(7, p(digit_7))
    # print(8, p(digit_8))
    # print(9, p(digit_9))
    #
    # print()
    # print(' ' + segment_a + segment_a + segment_a + ' ')
    # print(segment_b + '   ' + segment_c)
    # print(segment_b + '   ' + segment_c)
    # print(' ' + segment_d + segment_d + segment_d + ' ')
    # print(segment_e + '   ' + segment_f)
    # print(segment_e + '   ' + segment_f)
    # print(' ' + segment_g + segment_g + segment_g + ' ')

    answer = ''
    for v in value:
        v = set(v)
        if len(v) == 6 and segment_d not in v:
            answer += '0'
        if len(v) == 2:
            answer += '1'
        if len(v) == 5 and segment_e in v:
            answer += '2'
        if len(v) == 5 and segment_c in v and segment_f in v:
            answer += '3'
        if len(v) == 4:
            answer += '4'
        if len(v) == 5 and segment_b in v:
            answer += '5'
        if len(v) == 6 and segment_c not in v:
            answer += '6'
        if len(v) == 3:
            answer += '7'
        if len(v) == 7:
            answer += '8'
        if len(v) == 6 and segment_e not in v:
            answer += '9'

    # print()
    # print(answer)

    return int(answer)


def p(digits):
    word = ''
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g']
    for letter in letters:
        if letter in digits:
            word += letter
        else:
            word += '.'
    return word


if __name__ == '__main__':
    print()
    main()
