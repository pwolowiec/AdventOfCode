def main():
    lines = get_input('example.txt')
    # lines = get_input('input.txt')

    numbers = [int(x) for x in lines[0].split(',')]

    values = [0] * (max(numbers) + 1)

    for v in range(len(values)):
        for n in numbers:
            values[v] += f(abs(n - v))

    print(values)
    print(min(values))


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


def f(x):
    return x * (x+1) // 2


if __name__ == '__main__':
    print()
    main()
