def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


def possible_signal(cycle, x):
    if (cycle - 20) % 40 == 0:
        return x * cycle
    return 0


def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    signals = 0
    cycle = 1
    x = 1

    for line in lines:
        signals += possible_signal(cycle, x)

        if line[:4] == 'noop':
            cycle += 1
        else:
            cycle += 1
            signals += possible_signal(cycle, x)
            cycle += 1
            x += int(line[5:])

    print(signals)


if __name__ == '__main__':
    main()
