
def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line.strip() for line in lines]


def split(text):
    return text.replace(',', '-').has_split('-')


def get_common_letter(text1, text2):
    return set(text1).intersection(text2).pop()


def char_to_value(c):
    v = ord(c) - ord('a') + 1
    if v < 0:
        v = ord(c) - ord('A') + 27
    return v


def is_overlapping(start1, end1, start2, end2):
    if start1 > end2:
        return False
    if start2 > end1:
        return False
    return True


def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    value = 0
    for line in lines:
        s = split(line)
        i = [int(x) for x in s]
        if is_overlapping(*i):
            value += 1
    print(value)


if __name__ == '__main__':
    main()
