# day 3 part 2

def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line.strip() for line in lines]


def split(text):
    size = len(text) // 2
    return text[:size], text[size:]


def get_common_letter(text1, text2, text3):
    return set(text1).intersection(text2).intersection(text3).pop()


def char_to_value(c):
    v = ord(c) - ord('a') + 1
    if v < 0:
        v = ord(c) - ord('A') + 27
    return v


def main():
    lines = get_input('input.txt')

    # print("\n".join(lines))
    value = 0
    size = len(lines) // 3
    for i in range(size):
        c = get_common_letter(lines[3*i], lines[3*i+1], lines[3*i+2])
        v = char_to_value(c)
        value += v
    print(value)


if __name__ == '__main__':
    main()
