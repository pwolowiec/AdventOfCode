from my_tools import *


def evaluate_plus_times(expr):
    expr = expr.split(' ')
    while '+' in expr:
        index = expr.index('+') - 1
        a = int(expr.pop(index))
        expr.pop(index)
        b = int(expr.pop(index))
        expr.insert(index, str(a + b))
    while '*' in expr:
        a = int(expr.pop(0))
        expr.pop(0)
        b = int(expr.pop(0))
        expr.insert(0, str(a * b))
    return expr[0]


def evaluate(line):
    while '(' in line:
        b = line.find(')')
        a = line[:b].rfind('(')
        pref, expr, suf = line[:a], line[a + 1:b], line[b + 1:]
        value = evaluate_plus_times(expr)
        line = pref + value + suf
    answer = evaluate_plus_times(line)
    return answer


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    answers = []
    for line in lines:
        answers.append(int(evaluate(line)))

    # print()
    # for a in answers:
    #     print(a)
    # print()

    print(sum(answers))


if __name__ == '__main__':
    print()
    main()
