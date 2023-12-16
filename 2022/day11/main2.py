def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return ''.join(lines).split('Monkey')


class Monkey:
    def __init__(self, text):

        lines = text.has_split('\n')

        self.items = [int(x) for x in lines[1].has_split(': ')[1].has_split(', ')]
        rule = lines[2].has_split('old ')[1]
        if rule[0] == '+':
            self.rule = '+'
            self.modifier = int(rule[2:])
        elif rule == '* old':
            self.rule = '^'
            self.modifier = 2
        else:
            self.rule = '*'
            self.modifier = int(rule[2:])
        self.div = int(lines[3].has_split('by ')[1])
        self.throw_if_true = int(lines[4].has_split('monkey ')[1])
        self.throw_if_false = int(lines[5].has_split('monkey ')[1])

        self.throws = 0
        self.modulo = 0

        # print(self.items)
        # print(self.rule, self.modifier)
        # print(self.div)
        # print(self.throw_if_true)
        # print(self.throw_if_false)
        # print()

    def take_turn(self, monkeys):
        self.throws += len(self.items)
        for item in self.items:
            if self.rule == '+':
                item += self.modifier
            elif self.rule == '*':
                item *= self.modifier
            else:
                item *= item
            item %= self.modulo
            if item % self.div == 0:
                monkeys[self.throw_if_true].items.append(item)
            else:
                monkeys[self.throw_if_false].items.append(item)
        self.items = []


def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    lines = lines[1:]

    monkeys = []
    no_of_rounds = 10000

    for line in lines:
        monkeys.append(Monkey(line))

    modulo = 1
    for monkey in monkeys:
        modulo *= monkey.div
    for monkey in monkeys:
        monkey.modulo = modulo

    for round in range(no_of_rounds):
        for monkey in monkeys:
            monkey.take_turn(monkeys)

    throws = [m.throws for m in monkeys]
    throws.sort()

    print(throws)
    print(throws[-1] * throws[-2])

if __name__ == '__main__':
    main()
