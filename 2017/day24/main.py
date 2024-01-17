from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    data = process_lines(lines)
    values = get_values(data)
    edge_to_bridges = get_edge_to_bridges(data)
    graph = get_graph(edge_to_bridges, data)

    # for node in graph:
    #     for i in [0, 1]:
    #         print(f'{node}[{i}]: {values[node]}, {graph[node][i]}')
    # print()

    # print(part1(data, graph, values))
    print(part2(data, graph, values))


def part1(data, graph, values):
    return visit1(0, 0, data, graph, values, set())


def part2(data, graph, values):
    return visit2(0, 0, data, graph, values, set())[1]


def process_lines(lines):
    return [list(map(int, line.split('/'))) for line in lines]


def get_values(data):
    return [sum(elem) for elem in data]


def get_edge_to_bridges(data):
    edge_to_bridges = dict()
    for elem in data:
        edge_to_bridges[elem[0]] = []
        edge_to_bridges[elem[1]] = []
    for i, elem in enumerate(data):
        edge_to_bridges[elem[0]].append(i)
        edge_to_bridges[elem[1]].append(i)
    return edge_to_bridges


def get_graph(edge_to_bridges, data):
    graph = {i: {0: [], 1: []} for i in range(len(data))}
    for edge, nodes in edge_to_bridges.items():
        for a in nodes:
            for b in nodes:
                if a != b:
                    if data[a][0] == edge:
                        graph[a][0].append(b)
                    if data[a][1] == edge:
                        graph[a][1].append(b)
    return graph


def visit1(node, incoming_edge, data, graph, values, visited, indent=''):
    free_edge = 1 - data[node].index(incoming_edge)
    best = 0
    visited.add(node)
    for neighbor in graph[node][free_edge]:
        if neighbor not in visited:
            value = visit1(neighbor, data[node][free_edge], data, graph, values, visited, indent + ' ')
            best = max(best, value)
    visited.remove(node)
    return best + values[node]


def visit2(node, incoming_edge, data, graph, values, visited, indent=''):
    free_edge = 1 - data[node].index(incoming_edge)
    best = (0, 0)
    visited.add(node)
    for neighbor in graph[node][free_edge]:
        if neighbor not in visited:
            value = visit2(neighbor, data[node][free_edge], data, graph, values, visited, indent + ' ')
            if best[0] < value[0] or best[0] == value[0] and best[1] < value[1]:
                best = value
    visited.remove(node)
    return (best[0] + 1, best[1] + values[node])


if __name__ == '__main__':
    print()
    main()
