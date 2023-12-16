from math import inf

from my_tools import *


class Node:
    def __init__(self, name):
        self.name = name
        self.parent = None
        self.children = []

    def add_child(self, child):
        self.children.append(child)
        child.parent = self

    def get_checksum(self, orbits=0):
        total = orbits
        for child in self.children:
            total += child.get_checksum(orbits + 1)
        return total

    @property
    def neighbours(self):
        if self.parent is not None:
            return self.children + [self.parent]
        return self.children


def main():
    # lines = get_lines('example2.txt')
    lines = get_lines('input.txt')

    tree = dict()

    for line in lines:
        for n in line.split(')'):
            if n not in tree:
                tree[n] = Node(n)
    for line in lines:
        a, b = line.split(')')
        tree[a].add_child(tree[b])

    visited = {'YOU'}
    queue = [('YOU', 0)]
    while len(queue) > 0:
        node, distance = queue.pop(0)
        if node == 'SAN':
            print(distance - 2)
            break
        for neighbour in tree[node].neighbours:
            name = neighbour.name
            if name not in visited:
                visited.add(name)
                queue.append((name, distance + 1))


if __name__ == '__main__':
    print()
    main()
