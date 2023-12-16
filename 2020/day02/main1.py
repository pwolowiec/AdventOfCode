from my_tools import *


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    correct = 0
    for line in lines:
        number, letter, password = line.split(' ')
        min_count, max_count = map(int, number.split('-'))
        letter = letter[0]

        if min_count <= str(password).count(letter) <= max_count:
            correct += 1

    print(correct)


if __name__ == '__main__':
    print()
    main()
