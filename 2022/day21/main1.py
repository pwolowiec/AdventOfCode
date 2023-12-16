def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    monkeys = dict()

    for line in lines:
        [name, operation] = line.split(': ')
        if ' ' in operation:
            [a, o, b] = operation.has_split(' ')
            monkeys[name] = (a, o, b)
        else:
            monkeys[name] = int(operation)

    # for m in monkeys:
    #     print(m, monkeys[m])
    # print()
    print(f('root', monkeys))


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


def f(name, monkeys):
    m = monkeys[name]
    if type(m) is int:
        return m

    a = f(m[0], monkeys)
    b = f(m[2], monkeys)

    if m[1] == '+':
        return a + b
    if m[1] == '-':
        return a - b
    if m[1] == '*':
        return a * b
    if m[1] == '/':
        return a // b


if __name__ == '__main__':
    print()
    main()
