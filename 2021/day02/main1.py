def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    x = 0
    y = 0
    for line in lines:
        line = line.split(' ')
        command = line[0]
        value = int(line[1])
        if command == 'forward':
            x += value
        elif command == 'down':
            y += value
        else:
            y -= value

    print(x*y)


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
