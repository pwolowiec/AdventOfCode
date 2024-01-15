from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    bots = get_initial_status(lines)
    add_values_from_input(bots, lines)
    instructions = extract_instructions(lines)

    run(bots, instructions)
    print(bots[1000][0] * bots[1001][0] * bots[1002][0])


def run(bots, instructions):
    active_bots = [key for key, value in bots.items() if len(value) == 2]
    while active_bots:
        active_bot = active_bots.pop()

        low, high = min(bots[active_bot]), max(bots[active_bot])
        if low == 17 and high == 61:
            print(active_bot)
        a, b = instructions[active_bot]
        bots[active_bot] = []
        bots[a].append(low)
        bots[b].append(high)
        if a < 1000 and len(bots[a]) == 2:
            active_bots.append(a)
        if b < 1000 and len(bots[b]) == 2:
            active_bots.append(b)


def add_values_from_input(bots, lines):
    for line in lines:
        if line.startswith('value'):
            v, b = extract_numbers(line)
            bots[b].append(v)


def get_initial_status(lines):
    items = set()
    for line in lines:
        i = {int(m[4:]) for m in re.findall('bot [0-9]+', line)}
        items = items.union(i)
        i = {int(m[7:]) + 1000 for m in re.findall('output [0-9]+', line)}
        items = items.union(i)
    return {i: [] for i in items}


def extract_instructions(lines):
    instructions = dict()
    for line in lines:
        if line.startswith('bot'):
            a, line = get_next_number(line, 4)
            line = line[len(' gives low to '):]
            if line.startswith('bot'):
                b, line = get_next_number(line, 4)
            else:
                b, line = get_next_number(line, 7)
                b += 1000
            line = line[len(' and high to '):] + ' '
            if line.startswith('bot'):
                c, line = get_next_number(line, 4)
            else:
                c, line = get_next_number(line, 7)
                c += 1000
            instructions[a] = (b, c)
    return instructions


def get_next_number(line, prefix_len):
    line = line[prefix_len:]
    s = line.find(' ')
    return int(line[:s]), line[s:]


if __name__ == '__main__':
    print()
    main()
