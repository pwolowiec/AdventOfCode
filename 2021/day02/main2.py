def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    horizontal = 0
    depth = 0
    aim = 0

    for line in lines:
        line = line.split(' ')
        command = line[0]
        value = int(line[1])
        if command == 'forward':
            horizontal += value
            depth += aim * value
        elif command == 'down':
            aim += value
        else:
            aim -= value

    print(horizontal*depth)


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
