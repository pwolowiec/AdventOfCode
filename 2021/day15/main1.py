from collections import namedtuple
from math import inf

CoordsBase = namedtuple('CoordsBase', ['y', 'x'])
TimeNode = namedtuple("TimeNode", ['time', 'coords'])


class Coords(CoordsBase):
    def __add__(self, other):
        return Coords(self.y + other.end_y, self.x + other.end_x)


class PriorityQueue:
    def __init__(self):
        self.elems = []

    def size(self):
        return len(self.elems)

    def push(self, elem):
        self.elems.append(elem)
        self.upheap(self.size() - 1)

    def pop(self):
        self.swap(0, self.size() - 1)
        value = self.elems.pop()
        self.downheap(0)
        return value

    def is_empty(self):
        return self.size == 0

    def upheap(self, index):
        if index == 0:
            return
        parent = index // 2
        if self.time(index) < self.time(parent):
            self.swap(index, parent)
            self.upheap(parent)

    def downheap(self, index):
        child = min(index * 2, index * 2 + 1, key=self.time)
        if self.time(index) > self.time(child):
            self.swap(index, child)
            self.downheap(child)

    def swap(self, index1, index2):
        self.elems[index1], self.elems[index2] = self.elems[index2], self.elems[index1]

    def time(self, index):
        if index >= len(self.elems):
            return inf
        return self.elems[index].time


class Graph:
    def __init__(self, input_map, start_coords, end_coords):
        self.map = input_map
        self.start_coords = start_coords
        self.end_coords = end_coords
        self.neighbors = [Coords(-1, 0),
                          Coords(1, 0),
                          Coords(0, -1),
                          Coords(0, 1)]

    def dijkstra(self):
        visited = set()

        queue = PriorityQueue()
        queue.push(TimeNode(0, self.start_coords))
        while not queue.is_empty():
            elem = queue.pop()
            time, coords = elem.time, elem.coords
            if coords == self.end_coords:
                return time
            if coords in visited:
                continue
            visited.add(coords)
            for neighbor in self.neighbors:
                new_coords = coords + neighbor
                queue.push(TimeNode(time + self.map_value(new_coords), new_coords))

    def map_value(self, coords):
        return self.map[coords.end_y][coords.end_x]


def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    input_map, start_coords, end_coords = process_input(lines)
    graph = Graph(input_map, start_coords, end_coords)
    print(graph.dijkstra())


def process_input(lines):
    height, width = len(lines), len(lines[0])
    input_map = [[inf] * (width + 2)]
    for line in lines:
        row = [int(x) for x in line]
        input_map.append([inf] + row + [inf])
    input_map.append([inf] * (width + 2))
    return input_map, Coords(1, 1), Coords(height, width)


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
