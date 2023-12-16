from my_tools import *


class Graph:
    def __init__(self):
        self.nodes = dict()

    def add_edge(self, from_node, to_node, count):
        if from_node not in self.nodes:
            self.nodes[from_node] = []
        self.nodes[from_node].append((to_node, count))

    def get_neighbours(self, node):
        for neighbour in self.nodes[node]:
            yield neighbour


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    contains = dict()
    contained = dict()

    for line in lines:
        color, rest = line.split(' bags contain ')
        contains[color] = []
        if rest == 'no other bags.':
            continue
        bags = rest[:-1].split(', ')
        for bag in bags:
            count, bag = bag.split(' ', 1)
            count = int(count)
            if count == 1:
                bag = bag[:-4]
            else:
                bag = bag[:-5]
            contains[color].append((bag, count))

    for color in contains:
        contained[color] = []

    for color, content in contains.items():
        for bag, count in content:
            contained[bag].append(color)

    total = -1
    queue = ['shiny gold']
    visited = {'shiny gold'}
    while len(queue) > 0:
        total += 1
        color = queue.pop(0)
        for other in contained[color]:
            if other not in visited:
                visited.add(other)
                queue.append(other)
    print(total)

    # for color, content in contains.items():
    #     print(color, content)
    # print()
    # for color, content in contained.items():
    #     print(color, content)


if __name__ == '__main__':
    print()
    main()
