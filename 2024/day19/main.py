from tqdm import tqdm

from my_tools import *


class Vertex:
    def __init__(self, name=''):
        self.children = dict()
        self.end = False
        self.name = name

    def __str__(self):
        if self.name == '':
            return '.'
        return self.name

    def __repr__(self):
        return self.__str__()

    def print_tree(self):
        if self.end:
            print(self.name)
        for child in self.children.values():
            child.print_tree()


def main():
    # blocks = get_blocks_of_lines('example.txt')
    blocks = get_blocks_of_lines('input.txt')

    patterns = blocks[0][0].split(', ')
    lines = blocks[1]

    root = Vertex()
    for pattern in patterns:
        vertex = root
        for letter in pattern:
            if letter not in vertex.children:
                vertex.children[letter] = Vertex(vertex.name + letter)
            vertex = vertex.children[letter]
        vertex.end = True

    print(part1(lines, root))
    print(part2(lines, root))


def part1(lines, root):
    return sum(is_valid(line, root) for line in lines)


def part2(lines, root):
    return sum(count_valid(line, root) for line in lines)


def is_valid(line, root):
    return count_valid(line, root) > 0


def count_valid(line, root):
    vertices = defaultdict(int)
    vertices[root] = 1

    for letter in line:
        # print(letter, vertices)
        new_vertices = defaultdict(int)
        for vertex in vertices.keys():
            if letter not in vertex.children:
                continue
            child = vertex.children[letter]
            new_vertices[child] += vertices[vertex]
            if child.end:
                new_vertices[root] += vertices[vertex]
        vertices = new_vertices

    return vertices[root]


if __name__ == '__main__':
    print()
    main()
