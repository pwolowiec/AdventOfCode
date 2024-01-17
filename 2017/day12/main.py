from my_tools import *


def parse_lines(lines):
    connections = dict()
    for line in lines:
        numbers = extract_numbers(line)
        connections[numbers[0]] = numbers[1:]
    return connections


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    connections = parse_lines(lines)

    print(part1(connections))
    print(part2(connections))


def part1(connections):
    visited = set()
    bfs_queue = [0]
    while bfs_queue:
        node = bfs_queue.pop(0)
        if node in visited:
            continue
        visited.add(node)
        for neighbor in connections[node]:
            bfs_queue.append(neighbor)
    return len(visited)


def part2(connections):
    group_count = 0
    visited = set()
    for i in range(len(connections)):
        if i in visited:
            continue
        group_count += 1
        bfs_queue = [i]
        while bfs_queue:
            node = bfs_queue.pop(0)
            if node in visited:
                continue
            visited.add(node)
            for neighbor in connections[node]:
                bfs_queue.append(neighbor)
    return group_count


if __name__ == '__main__':
    print()
    main()
