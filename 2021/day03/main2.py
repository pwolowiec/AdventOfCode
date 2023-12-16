def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    numbers = [list(line) for line in lines]

    oxygen = from_binary(get_oxygen(numbers))
    co2 = from_binary(get_co2(numbers))

    print(oxygen*co2)


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


def count_bits(numbers, index):
    height = len(numbers)
    count = 0
    for i in range(height):
        count += int(numbers[i][index])
    return count


def get_oxygen(numbers):
    width = len(numbers[0])
    for index in range(width):
        if len(numbers) == 1:
            break
        count = count_bits(numbers, index)
        if count * 2 >= len(numbers):
            bit = 1
        else:
            bit = 0
        numbers = [number for number in numbers if int(number[index]) == bit]

    return numbers[0]


def get_co2(numbers):
    width = len(numbers[0])
    for index in range(width):
        if len(numbers) == 1:
            break
        count = count_bits(numbers, index)
        if count * 2 < len(numbers):
            bit = 1
        else:
            bit = 0
        numbers = [number for number in numbers if int(number[index]) == bit]

    return numbers[0]


def from_binary(number):
    width = len(number)
    value = 0
    for j in range(width):
        index = width - j - 1
        value += int(number[index]) * pow(2, j)
    return value


if __name__ == '__main__':
    print()
    main()
