from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    connections = get_connections(lines)
    nodes = list(connections)

    start = nodes[0]
    group0 = {start}
    group1 = set()

    for i, end in enumerate(nodes[1:]):
        c = count_paths(connections, start, end)
        print(f'{i}/{len(nodes)} {start} {end} {c}')
        if c == 3:
            group1.add(end)
        else:
            group0.add(end)

    print(len(group0) * len(group1))


def count_paths(connections, start, end):
    total = 0
    saturated_edges = set()
    while dfs(connections, saturated_edges, start, end):
        total += 1
    return total


def dfs(connections, saturated_edges, start, end):
    visited = set()
    source = ''
    saturate(start, source, saturated_edges)
    stack = [(source, start, False)]
    while stack:
        prev, node, is_exit = stack.pop()
        if is_exit:
            # visited.remove(node)
            saturate(node, prev, saturated_edges)
            continue
        visited.add(node)
        saturate(prev, node, saturated_edges)
        if node == end:
            return True
        stack.append((prev, node, True))
        for neighbor in connections[node]:
            if neighbor in visited or (node, neighbor) in saturated_edges:
                continue
            stack.append((node, neighbor, False))
    return False


def saturate(a, b, saturated_edges):
    edge = (a, b)
    reversed_edge = (b, a)
    if reversed_edge in saturated_edges:
        saturated_edges.remove(reversed_edge)
    else:
        saturated_edges.add(edge)


def get_connections(lines):
    connections = dict()
    for line in lines:
        left, right = line.split(': ')
        right = right.split(' ')
        for elem in [left] + right:
            if elem not in connections:
                connections[elem] = set()
        for elem in right:
            connections[left].add(elem)
            connections[elem].add(left)
    return connections


if __name__ == '__main__':
    print()
    main()
