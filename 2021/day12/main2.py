from copy import copy, deepcopy


def main():
    # lines = get_input('example.txt')  # 36
    # lines = get_input('example2.txt')  # 103
    # lines = get_input('example3.txt')  # 3509
    lines = get_input('input.txt')  # 83475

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
    total *= len(small_nodes) - 3
    total *= -1

    for small_node in small_nodes - {start_node, end_node}:
        count = 0
        queue = [(start_node, {start_node}, False)]
        while len(queue) > 0:
            (node, small_visited, exception_made) = queue.pop()
            if node == small_node and not exception_made:
                small_visited.remove(node)
                exception_made = True
            for neighbor in neighbors[node]:
                if neighbor == end_node:
                    count += 1
                elif neighbor not in small_visited:
                    new_visited = copy(small_visited)
                    if neighbor in small_nodes:
                        new_visited.add(neighbor)
                    queue.append((neighbor, new_visited, exception_made))
        total += count

    print(total)


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
