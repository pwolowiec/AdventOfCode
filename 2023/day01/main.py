from my_tools import *


def main():
    # lines = get_lines('example1.txt')
    # lines = get_lines('example2.txt')
    lines = get_lines('input.txt')

    numbers_dict = {'one': '1',
                    'two': '2',
                    'three': '3',
                    'four': '4',
                    'five': '5',
                    'six': '6',
                    'seven': '7',
                    'eight': '8',
                    'nine': '9',
                    '1': '1',
                    '2': '2',
                    '3': '3',
                    '4': '4',
                    '5': '5',
                    '6': '6',
                    '7': '7',
                    '8': '8',
                    '9': '9',
                    '0': '0'
                    }

    total = 0
    for line in lines:
        numbers = ''
        for i in range(len(line)):
            for key in numbers_dict:
                if line[i:].startswith(key):
                    numbers += numbers_dict[key]

        value = int(numbers[0] + numbers[-1])
        total += value

    print(total)


if __name__ == '__main__':
    print()
    main()
