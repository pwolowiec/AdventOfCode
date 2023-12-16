from my_tools import *


def evaluate_without_parentheses(expr):
    expr = expr.split(' ')
    while len(expr) > 1:
        a = int(expr.pop(0))
        op = expr.pop(0)
        b = int(expr.pop(0))
        if op == '+':
            expr.insert(0, str(a + b))
        else:
            expr.insert(0, str(a * b))
    return expr[0]


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    answers = []
    for line in lines:
        while '(' in line:
            b = line.find(')')
            a = line[:b].rfind('(')
            pref, expr, suf = line[:a], line[a + 1:b], line[b + 1:]
            value = evaluate_without_parentheses(expr)
            line = pref + value + suf
        answers.append(int(evaluate_without_parentheses(line)))

    # print()
    # for a in answers:
    #     print(a)
    # print()

    print(sum(answers))


if __name__ == '__main__':
    print()
    main()
