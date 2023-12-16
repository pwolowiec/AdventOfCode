def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    scores = dict()
    scores[')'] = 3
    scores[']'] = 57
    scores['}'] = 1197
    scores['>'] = 25137

    total = 0
    for line in lines:
        count = dict()
        count[')'] = 0
        count[']'] = 0
        count['}'] = 0
        count['>'] = 0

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
                    total += scores[c]
                    break

    print()
    print(total)


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
