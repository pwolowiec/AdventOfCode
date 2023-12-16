def main():
    lines = get_input('example.txt')
    # lines = get_input('input.txt')

    count = 0
    for i in range(3, len(lines)):
        if int(lines[i]) > int(lines[i-3]):
            count += 1

    print(count)


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()

