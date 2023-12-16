from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    moves = 100

    numbers = list(map(int, lines[0]))
    for _ in range(moves):
        selected = numbers[0]
        destination = selected
        while destination not in numbers[4:]:
            destination -= 1
            if destination == 0:
                destination = 9
        destination_index = numbers[4:].index(destination) + 4

        numbers = numbers[4:destination_index + 1] + numbers[1:4] + numbers[destination_index + 1:] + numbers[0:1]

    index = numbers.index(1)
    numbers = numbers[index+1:] + numbers[:index]
    numbers = list(map(str, numbers))

    print(''.join(numbers))


if __name__ == '__main__':
    print()
    main()
