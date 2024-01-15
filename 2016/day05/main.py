from my_tools import *
import hashlib


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')
    line = lines[0]

    # print(part1(line))
    print(part2(line))


def part1(line):
    answer = ''
    for i in integers_from(0):
        if len(answer) == 8:
            return answer
        text = line + str(i)
        result = hashlib.md5(text.encode()).hexdigest()
        if result.startswith('00000'):
            answer += result[5]


def part2(line):
    answer = '        '
    counter = 0
    for i in integers_from(0):
        if counter == 8:
            return answer
        text = line + str(i)
        result = hashlib.md5(text.encode()).hexdigest()
        if result.startswith('00000'):
            index, value = int(result[5], 16), result[6]
            if index < 8 and answer[index] == ' ':
                answer = answer[:index] + value + answer[index + 1:]
                counter += 1


if __name__ == '__main__':
    print()
    main()
