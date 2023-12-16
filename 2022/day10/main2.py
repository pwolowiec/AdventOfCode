def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


def possible_signal(cycle, x):
    if abs(cycle % 40 - x) < 2:
        return '#'
    return '.'


def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    cycle = 0
    x = 1
    signal = ''

    for line in lines:
        signal += possible_signal(cycle, x)

        if line[:4] == 'noop':
            cycle += 1
        else:
            cycle += 1
            signal += possible_signal(cycle, x)
            cycle += 1
            x += int(line[5:])

    for i in range(6):
        print(signal[40*i:40*(i+1)])


if __name__ == '__main__':
    main()
