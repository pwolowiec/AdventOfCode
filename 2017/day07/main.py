from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    data = parse_lines(lines)
    revere_map = get_reverse_map(data)

    print(part1(revere_map))
    print(part2(data, revere_map))


def parse_lines(lines):
    data = dict()
    for line in lines:
        line = line.replace(',', '')
        line = line.split(' ')
        name = line[0]
        weight, line = int(line[1][1:-1]), line[2:]
        children = []
        if line:
            children = line[1:]
        data[name] = {'weight': weight, 'children': children}
    return data


def get_reverse_map(data):
    revere_map = {name: None for name in data}
    for name, value in data.items():
        for child in value['children']:
            revere_map[child] = name
    return revere_map


def part1(revere_map):
    for k, v in revere_map.items():
        if not v:
            return k


def part2(data, revere_map):
    for v in data.values():
        v['original_weight'] = v['weight']
    unprocessed_children_count = {name: len(data[name]['children']) for name in data}
    processing_queue = [k for k, v in unprocessed_children_count.items() if v == 0]
    while processing_queue:
        elem = processing_queue.pop(0)
        if data[elem]['children']:
            total_children_weight = 0
            weights = dict()
            for child in data[elem]['children']:
                total_children_weight += data[child]['weight']
            for child in data[elem]['children']:
                weights[data[child]['weight']] = 0
            for child in data[elem]['children']:
                weights[data[child]['weight']] += 1
            if len(weights) > 1:
                normal, odd = 0, 0
                for w, c in weights.items():
                    if c > 1:
                        normal = w
                    else:
                        odd = w
                for child in data[elem]['children']:
                    if data[child]['weight'] == odd:
                        return normal - odd + data[child]['original_weight']
            data[elem]['weight'] += total_children_weight

        parent = revere_map[elem]
        unprocessed_children_count[parent] -= 1
        if unprocessed_children_count[parent] == 0:
            processing_queue.append(parent)


if __name__ == '__main__':
    print()
    main()
