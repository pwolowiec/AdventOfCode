from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    print(decompressed_len(lines[0]))


def decompressed_len(line):
    answer = 0
    while ')' in line:
        left = line.find('(')
        right = line.find(')')
        answer += left
        a, b = extract_numbers(line[left + 1:right])
        answer += b * decompressed_len(line[right + 1: right + 1 + a])
        line = line[right + 1 + a:]
    answer += len(line)
    return answer


if __name__ == '__main__':
    print()
    main()
