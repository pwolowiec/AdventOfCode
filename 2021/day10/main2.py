def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    scores = dict()
    scores[')'] = 1
    scores[']'] = 2
    scores['}'] = 3
    scores['>'] = 4

    totals = []
    for line in lines:
        count = dict()
        count[')'] = 0
        count[']'] = 0
        count['}'] = 0
        count['>'] = 0

        process_line(line, scores, totals)

    totals.sort()

    print()
    print(totals)
    print(totals[len(totals) // 2])


def process_line(line, scores, totals):
    stack = []
    for c in line:
        if c == '(':
            stack.append(')')
        elif c == '[':
            stack.append(']')
        elif c == '{':
            stack.append('}')
        elif c == '<':
            stack.append('>')
        else:
            x = stack.pop()
            if x != c:
                return
    total = 0
    while len(stack) != 0:
        x = stack.pop()
        total *= 5
        total += scores[x]
    totals.append(total)


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
