from collections import namedtuple
from copy import copy

Node = namedtuple('Node', ['rate', 'neighbors'])


def main():
    # lines, time = get_input('example.txt'), 30  # 1651
    lines, time = get_input('input.txt'), 30

    nodes = get_nodes(lines)

    for name, node in nodes.items():
        print(name, node.rate, node.neighbors)
    print()

    positive_rate_nodes = []
    for name, node in nodes.items():
        if node.rate > 0:
            positive_rate_nodes.append(name)
    important_nodes = ['AA'] + positive_rate_nodes

    # for name, node in important_nodes.items():
    #     print(name, node.rate, node.neighbors)
    # print()

    distances = dict()
    for name in important_nodes:
        node_distances = dict()
        node_distances[name] = 0
        queue = [name]
        while len(queue) > 0:
            n = queue.pop(0)
            for neighbor in nodes[n].neighbors:
                if neighbor not in node_distances:
                    node_distances[neighbor] = node_distances[n] + 1
                    queue.append(neighbor)
        distances[name] = node_distances

    s = '  '
    for name in important_nodes:
        s += '    ' + name
    print(s)
    for name in important_nodes:
        s = name + '  '
        for name2 in important_nodes:
            s += '  {0:2d}  '.format(distances[name][name2])
        print(s)

    best = f('AA', copy(set(positive_rate_nodes)), time, distances, nodes)

    print()
    print(best)


def f(current_node, nodes_left, time, distances, nodes_data):
    if time <= 0:
        return 0
    current_value = time * nodes_data[current_node].rate
    best_next_value = 0
    for node in nodes_left:
        best_next_value = max(best_next_value, f(
            node,
            copy(nodes_left - {node}),
            time - distances[current_node][node] - 1,
            distances,
            nodes_data))

    return current_value + best_next_value


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


def get_nodes(lines):
    nodes = dict()
    for line in lines:
        line = line.has_split()
        name = line[1]
        rate = line[4][5:-1]
        neighbours = ''.join(line[9:]).split(',')
        nodes[name] = Node(int(rate), neighbours)
    return nodes


if __name__ == '__main__':
    print()
    main()

# 1552 < 1600 < answer < 1950
