from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    line = lines[0]
    numbers = list(map(int, line))

    print(part1(numbers))
    print(part2(numbers))


def part1(numbers):
    disk = []
    for i, number in enumerate(numbers):
        for j in range(number):
            if i % 2 == 0:
                disk.append(i // 2)
            else:
                disk.append('.')
    back = len(disk) - 1
    new_disk = []
    for i, value in enumerate(disk):
        if value != '.':
            new_disk.append(value)
        else:
            new_disk.append(disk[back])
            back -= 1
            while disk[back] == '.':
                back -= 1
        if i >= back:
            break
    return checksum(new_disk)


def part2(numbers):
    disk = []
    files = []
    spaces = []
    for i, number in enumerate(numbers):
        if i % 2 == 0:
            files.append((i // 2, len(disk), number))
            for j in range(number):
                disk.append(i // 2)
        else:
            spaces.append((len(disk), number))
            for j in range(number):
                disk.append('.')

    for file_number, file_index, file_size in reversed(files):
        for i, (space_index, space_size) in enumerate(spaces):
            if space_index > file_index:
                break
            if space_size >= file_size:
                spaces[i] = (space_index + file_size, space_size - file_size)
                for i in range(file_size):
                    disk[space_index] = file_number
                    disk[file_index] = '.'
                    space_index += 1
                    file_index += 1
                break

    return checksum(disk)


def checksum(new_disk):
    total = 0
    for i, value in enumerate(new_disk):
        if value != '.':
            total += i * value
    return total


if __name__ == '__main__':
    print()
    main()
