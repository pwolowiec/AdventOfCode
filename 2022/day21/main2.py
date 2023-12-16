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

    monkeys['humn'] = 'x'

    # for m in monkeys:
    #     print(m, monkeys[m])
    # print()

    root = monkeys['root']

    a = f(root[0], monkeys)
    b = f(root[2], monkeys)

    x = g(root[0], monkeys, b)

    print()
    print(x)


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


def f(name, monkeys):
    m = monkeys[name]
    if type(m) is int:
        return m
    if m == 'x':
        return 'x'

    a = f(m[0], monkeys)
    b = f(m[2], monkeys)

    if type(a) is not int or type(b) is not int:
        return 'x'

    v = 0
    if m[1] == '+':
        v = a + b
    if m[1] == '-':
        v = a - b
    if m[1] == '*':
        v = a * b
    if m[1] == '/':
        v = a // b

    monkeys[name] = v
    return v


def g(name, monkeys, value):
    m = monkeys[name]
    # print(name, m)

    if m == 'x':
        return value

    if type(monkeys[m[0]]) is int:              # v ? x = value
        v = monkeys[m[0]]
        x = m[2]
        if m[1] == '+':
            return g(x, monkeys, value - v)     # v + x = value     =>      x = value - v
        if m[1] == '-':
            return g(x, monkeys, v - value)     # v - x = value     =>      x = v - value
        if m[1] == '*':
            return g(x, monkeys, value // v)    # v * x = value     =>      x = value / v
        if m[1] == '/':
            return g(x, monkeys, v // value)    # v / x = value     =>      x = v / value

    elif type(monkeys[m[2]]) is int:            # x ? v = value
        v = monkeys[m[2]]
        x = m[0]
        if m[1] == '+':
            return g(x, monkeys, value - v)     # x + v = value     =>      x = value - v
        if m[1] == '-':
            return g(x, monkeys, value + v)     # x - v = value     =>      x = value + v
        if m[1] == '*':
            return g(x, monkeys, value // v)    # x * v = value     =>      x = value / v
        if m[1] == '/':
            return g(x, monkeys, value * v)     # x / v = value     =>      x = value * v




if __name__ == '__main__':
    print()
    main()
