def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    inf = float('inf')
    prev_value = inf

    count = 0
    for line in lines:
        value = int(line)
        if value > prev_value:
            count += 1
        prev_value = value

    print(count)


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
