from my_tools import *


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    correct = 0
    for line in lines:
        number, letter, password = line.split(' ')
        a, b = map(int, number.split('-'))
        letter = letter[0]

        if bool(password[a-1] == letter) != bool(password[b-1] == letter):
            correct += 1

    print(correct)


if __name__ == '__main__':
    print()
    main()
