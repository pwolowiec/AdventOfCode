from copy import copy


def main():
    # lines = get_input('example.txt')  # 10
    # lines = get_input('example2.txt')  # 19
    # lines = get_input('example3.txt')  # 226
    lines = get_input('input.txt')  # 3230

    for line in lines:
        print(line)
    print()

    nodes = set()
    for line in lines:
        [node1, node2] = line.split('-')
        nodes.add(node1)
        nodes.add(node2)

    start_node = 'start'
    end_node = 'end'
    small_nodes = set([node for node in nodes if node == node.lower()])

    neighbors = dict()
    for node in nodes:
        neighbors[node] = []

    for line in lines:
        [node1, node2] = line.split('-')
        neighbors[node1].append(node2)
        neighbors[node2].append(node1)

    total = 0
    queue = [(start_node, set())]
    while len(queue) > 0:
        (node, small_visited) = queue.pop()
        if node in small_nodes:
            small_visited.add(node)
        for neighbor in neighbors[node]:
            if neighbor == end_node:
                total += 1
            elif neighbor not in small_visited:
                queue.append((neighbor, copy(small_visited)))

    print(total)


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
