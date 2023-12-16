from my_tools import *



def main():
    # blocks = get_blocks_of_lines('example.txt')
    blocks = get_blocks_of_lines('input.txt')

    text = blocks[1][0]

    length = len(text)
    left_parenthesis = text.count('(')
    right_parenthesis = text.count(')')
    commas = text.count(',')

    print(text)
    print(length, left_parenthesis, right_parenthesis, commas)
    print(length - left_parenthesis - right_parenthesis - 2 * commas - 1)


if __name__ == '__main__':
    print()
    main()
