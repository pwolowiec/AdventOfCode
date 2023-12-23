import math

from my_tools import *


def main():
    # lines = get_lines('example.txt')
    # lines = get_lines('example2.txt')
    lines = get_lines('input.txt')

    cells = get_calls(lines)
    inputs = get_inputs(cells)

    print(part1(cells, inputs))
    print(part2(cells, inputs))


def get_calls(lines):
    cells = dict()
    for line in lines:
        name, targets = line.split(' -> ')
        if name[0] == '%':
            t, name = '%', name[1:]
        elif name[0] == '&':
            t, name = '&', name[1:]
        else:
            t = 'b'
        targets = targets.split(', ')
        cells[name] = (t, targets)
    for t, outputs in list(cells.values()):
        for output in outputs:
            if output not in cells:
                cells[output] = ('b', [])
    return cells


def get_inputs(cells):
    inputs = dict()
    for cell in cells:
        inputs[cell] = dict()
    for cell in cells:
        _, outputs = cells[cell]
        for output in outputs:
            inputs[output][cell] = 0
    return inputs


def part1(cells, inputs):
    states = {c: 0 for c in cells}
    counts = [0, 0]
    for _ in range(1000):
        queue = [('button', 'broadcaster', 0)]
        while queue:
            input_name, name, value = queue.pop(0)
            counts[value] += 1

            send_signal(cells, inputs, states, queue, input_name, name, value)

    return counts[0] * counts[1]


def part2(cells, inputs):
    states = {c: 0 for c in cells}
    end_node = 'hf'
    special_times = dict()
    for counter in integers_from(1):
        queue = [('button', 'broadcaster', 0)]
        while queue:
            input_name, name, value = queue.pop(0)

            if name == 'hf' and value == 1:
                if input_name not in special_times:
                    special_times[input_name] = counter
                if len(special_times) == len(inputs[end_node]):
                    return math.lcm(*special_times.values())

            send_signal(cells, inputs, states, queue, input_name, name, value)


def send_signal(cells, inputs, states, queue, input_name, name, value):
    t, outputs = cells[name]
    if t == 'b':
        for output in outputs:
            queue.append((name, output, value))
    elif t == '%':
        if value == 0:
            states[name] = 1 - states[name]
            for output in outputs:
                queue.append((name, output, states[name]))
    else:
        inputs[name][input_name] = value
        to_send = 1
        if all(v == 1 for v in inputs[name].values()):
            to_send = 0
        for output in outputs:
            queue.append((name, output, to_send))


if __name__ == '__main__':
    print()
    main()
