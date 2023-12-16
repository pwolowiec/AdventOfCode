from functools import cache

from my_tools import *

rules = dict()


@cache
def matches_rule(rule_index, message):
    rule = rules[rule_index]
    if rule == 'a':
        return message == 'a'
    if rule == 'b':
        return message == 'b'
    for r in rule:
        if len(r) == 1:
            if matches_rule(r[0], message):
                return True
        elif len(r) == 2:
            left_index, right_index = r[0], r[1]
            for split_index in range(1, len(message)):
                left_message, right_message = message[:split_index], message[split_index:]
                if matches_rule(left_index, left_message) and matches_rule(right_index, right_message):
                    return True
        elif len(r) == 3:
            index1, index2, index3 = r[0], r[1], r[2]
            for split1 in range(1, len(message) - 1):
                for split2 in range(split1 + 1, len(message)):
                    message1, message2, message3 = message[:split1], message[split1:split2], message[split2:]
                    if (matches_rule(index1, message1)
                            and matches_rule(index2, message2)
                            and matches_rule(index3, message3)):
                        return True
    return False


def main():
    # lines = get_input('example2.txt')
    lines = get_lines('input2.txt')

    rule_lines, messages = '\n'.join(lines).split('\n\n')

    rule_lines = rule_lines.split('\n')
    for line in rule_lines:
        a, b = line.split(': ')
        a = int(a)
        if b == '"a"':
            rules[a] = 'a'
        elif b == '"b"':
            rules[a] = 'b'
        else:
            b = b.split(' | ')
            b = [list(map(int, x.split(' '))) for x in b]
            # b = [list(map(lambda l: f'{int(l):3}', x.split(' '))) for x in b]
            rules[a] = b

    # for i in range(max(rules.keys()) + 1):
    #     if i in rules:
    #         print(f'{i:3}: {rules[i]}')
    # print()

    messages = messages.split('\n')
    valid_count = 0
    for index, line in enumerate(messages):
        print(f'{index + 1:3} out of {len(messages)}')
        if matches_rule(0, line):
            valid_count += 1

    print()
    print(valid_count)


if __name__ == '__main__':
    print()
    main()
