def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    numbers = [list(line) for line in lines]
    height = len(numbers)
    width = len(numbers[0])
    count = [0] * width
    for i in range(height):
        row = numbers[i]
        for j in range(width):
            count[j] += int(row[j])

    gamma = 0
    epsilon = 0

    for j in range(width):
        index = width - j - 1
        if count[index] * 2 > height:
            gamma += pow(2, j)
        else:
            epsilon += pow(2, j)

    print(gamma*epsilon)


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
