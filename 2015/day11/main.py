from my_tools import *
import string


def increment(line):
    line = list(line)
    for i in range(len(line) - 1, -1, -1):
        if line[i] != 'z':
            line[i] = chr(ord(line[i]) + 1)
            return ''.join(line)
        else:
            line[i] = 'a'
    return ''.join(line)


def is_valid(line):
    alphabet = ''.join(string.ascii_lowercase)

    if 'i' in line or 'o' in line or 'l' in line:
        return False

    if sum(map(lambda x: line.count(x + x), alphabet)) < 2:
        return False

    for a, b, c in zip(alphabet, alphabet[1:], alphabet[2:]):
        if a + b + c in line:
            return True
    return False


def process(line):
    print()
    print(line)
    line = increment(line)
    while not is_valid(line):
        line = increment(line)
        print(line)
    return line


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    for line in lines:
        # process(line)
        process(process(line))


if __name__ == '__main__':
    print()
    main()
