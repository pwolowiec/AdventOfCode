from my_tools import *


class Node:
    def __init__(self):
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


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    tree = dict()

    for line in lines:
        for n in line.split(')'):
            if n not in tree:
                tree[n] = Node()
    for line in lines:
        a, b = line.split(')')
        tree[a].add_child(tree[b])

    print(tree['COM'].get_checksum())


if __name__ == '__main__':
    print()
    main()
