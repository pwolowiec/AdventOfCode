import math
import re
from collections import namedtuple, defaultdict
from itertools import chain, combinations, count

Coords3Base = namedtuple('Coords3Base', ['x', 'y', 'z'])
CoordsBase = namedtuple('CoordsBase', ['y', 'x'])


class Coords(CoordsBase):
    y: int
    x: int

    north_west: "Coords"
    north: "Coords"
    north_east: "Coords"
    east: "Coords"
    south_east: "Coords"
    south: "Coords"
    south_west: "Coords"
    west: "Coords"

    @staticmethod
    def from_ULDR(arrow):
        return {
            'U': Coords.north,
            'R': Coords.east,
            'D': Coords.south,
            'L': Coords.west
        }[arrow]

    def to_ULDR(self):
        return {
            Coords.north: 'U',
            Coords.east: 'R',
            Coords.south: 'D',
            Coords.west: 'L'
        }[self]

    @staticmethod
    def from_arrow(arrow):
        return {
            '^': Coords.north,
            '>': Coords.east,
            'v': Coords.south,
            '<': Coords.west
        }[arrow]

    def to_arrow(self):
        return {
            Coords.north: '^',
            Coords.east: '>',
            Coords.south: 'v',
            Coords.west: '<'
        }[self]

    @staticmethod
    def from_pipe(pipe):
        return {
            '|': [Coords(-1, 0), Coords(1, 0)],
            '-': [Coords(0, -1), Coords(0, 1)],
            'L': [Coords(-1, 0), Coords(0, 1)],
            'J': [Coords(-1, 0), Coords(0, -1)],
            '7': [Coords(1, 0), Coords(0, -1)],
            'F': [Coords(1, 0), Coords(0, 1)]
        }[pipe]

    def __post_init__(self):
        self.y = int(self.y)
        self.x = int(self.x)

    def __neg__(self):
        return Coords(-self.y, -self.x)

    def __add__(self, other):
        return Coords(self.y + other.y, self.x + other.x)

    def __sub__(self, other):
        return Coords(self.y - other.y, self.x - other.x)

    def __mul__(self, other: int):
        return Coords(self.y * other, self.x * other)

    def __floordiv__(self, other: int):
        return Coords(self.y // other, self.x // other)

    def __mod__(self, other: int):
        return Coords(self.y % other, self.x % other)

    def distance(self):
        return self.y * self.y + self.x * self.x

    def four_neighbours(self):
        return map(lambda n: self + n, Coords.four_neighbour_directions())

    def eight_neighbours(self):
        return map(lambda n: self + n, Coords.eight_neighbour_directions())

    def nine_neighbours(self):
        return map(lambda n: self + n, Coords.nine_neighbour_directions())

    @staticmethod
    def four_neighbour_directions():
        return [Coords.north,
                Coords(0, 1),
                Coords(1, 0),
                Coords(0, -1)]

    @staticmethod
    def eight_neighbour_directions():
        return [Coords.north_west,
                Coords.north,
                Coords(-1, 1),
                Coords(0, -1),
                Coords(0, 1),
                Coords(1, -1),
                Coords(1, 0),
                Coords(1, 1)]

    @staticmethod
    def nine_neighbour_directions():
        return [Coords.north_west,
                Coords.north,
                Coords(-1, 1),
                Coords(0, -1),
                Coords(0, 0),
                Coords(0, 1),
                Coords(1, -1),
                Coords(1, 0),
                Coords(1, 1)]

    def rotated_clockwise(self):
        return Coords(self.x, -self.y)

    def rotated_counterclockwise(self):
        return Coords(-self.x, self.y)

    @staticmethod
    def pairwise_min(a: CoordsBase, b: CoordsBase):
        return Coords(min(a.y, b.y), min(a.x, b.x))

    @staticmethod
    def pairwise_max(a: CoordsBase, b: CoordsBase):
        return Coords(max(a.y, b.y), max(a.x, b.x))

    @staticmethod
    def manhattan_distance(a: CoordsBase, b: CoordsBase):
        return abs(a.y - b.y) + abs(a.x - b.x)

    def __str__(self):
        return f'({self.x} {self.y})'

    def __repr__(self):
        return self.__str__()


Coords.north_west = Coords(-1, -1)
Coords.north = Coords(-1, 0)
Coords.north_east = Coords(-1, 1)
Coords.east = Coords(0, 1)
Coords.south_east = Coords(1, 1)
Coords.south = Coords(1, 0)
Coords.south_west = Coords(1, -1)
Coords.west = Coords(0, -1)


class Coords3(Coords3Base):
    x: int
    y: int
    z: int

    def __post_init__(self):
        self.x = int(self.x)
        self.y = int(self.y)
        self.z = int(self.z)

    def __abs__(self):
        return Coords3(abs(self.x), abs(self.y), abs(self.z))

    def sign(self):
        return Coords3(sign(self.x), sign(self.y), sign(self.z))

    def __add__(self, other):
        return Coords3(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other):
        return Coords3(self.x - other.x, self.y - other.y, self.z - other.z)

    def __mul__(self, other):
        return Coords3(self.x * other, self.y * other, self.z * other)

    def __truediv__(self, other):
        return Coords3(self.x / other, self.y / other, self.z / other)

    def any_less_than(self, other):
        return self.x < other.x or self.y < other.y or self.z < other.z

    def __le__(self, other):
        return self.x <= other.x and self.y <= other.y and self.z <= other.z

    def coords_sum(self):
        return self.x + self.y + self.z

    def neighbours_26(self):
        return list(map(lambda n: self + n, Coords3.neighbour_directions_26()))

    def dot(self, other):
        return self.x * other.x + self.y * other.y + self.z * other.z

    def cross(self, other):
        return Coords3(self.y * other.z - other.y * self.z,
                       self.z * other.x - other.z * self.x,
                       self.x * other.y - other.x * self.y)

    def norm2(self):
        return self.x * self.x + self.y * self.y + self.z * self.z

    def norm(self):
        math.sqrt(self.norm2())

    @staticmethod
    def from_str(s):
        return Coords3(*map(int, s.split(',')))

    @staticmethod
    def neighbour_directions_26():
        for x in [-1, 0, 1]:
            for y in [-1, 0, 1]:
                for z in [-1, 0, 1]:
                    if x or y or z:
                        yield Coords3(x, y, z)


def get_lines(filename):
    with open(filename, 'r') as file:
        lines = file.readlines()
    return [line[:-1] for line in lines]


def get_blocks_of_lines(filename):
    lines = get_lines(filename)
    return [t.split('\n') for t in '\n'.join(lines).split('\n\n')]


def powerset(iterable):
    s = list(iterable)
    return chain.from_iterable(combinations(s, r) for r in range(len(s) + 1))


class Grid:
    def __init__(self, lines, default_symbol=''):
        self.grid = defaultdict(lambda: default_symbol)
        self.low = Coords(0, 0)
        self.high = Coords(len(lines), len(lines[0]))
        for y, x in self.yx_range():
            self.grid[Coords(y, x)] = lines[y][x]

    def get_all_items(self):
        for coords in self.get_all_coords():
            yield coords, self.grid[coords]

    def get_all_coords(self):
        for y, x in self.yx_range():
            yield Coords(y, x)

    def yx_range(self):
        for y in self.y_range():
            for x in self.x_range():
                yield y, x

    def y_range(self):
        return range(self.low.y, self.high.y)

    def x_range(self):
        return range(self.low.x, self.high.x)

    def __str__(self):
        s = ''
        for y in self.y_range():
            s += self._row_str(y) + '\n'
        return s

    def _row_str(self, y):
        return ''.join([str(self.grid[Coords(y, x)]) for x in self.x_range()])

    def __getitem__(self, key):
        return self.grid[Coords(key[0], key[1])]

    def __setitem__(self, key, value):
        self.grid[Coords(key[0], key[1])] = value

    def transform_values(self, f):
        for coords, value in self.get_all_items():
            self.grid[coords] = f(value)

    def find_first(self, value) -> Coords:
        for c, v in self.get_all_items():
            if value == v:
                return c


class OldGrid:
    class Node:
        def __init__(self, grid, coords: Coords, value):
            self.grid = grid
            self.coords = coords
            self.value = value

        def eight_neighbours(self):
            return [self.grid.node(n) for n in self.coords.eight_neighbours()]

        def __str__(self):
            return str(self.value)

    def __init__(self, lines):
        self.grid = dict()
        self.height = len(lines)
        self.width = len(lines[0])
        self.has_border = False
        for y, x in self.yx_range():
            self.add_node(y, x, lines[y][x])

    def yx_range(self, include_border=False):
        for y in self.y_range(include_border):
            for x in self.x_range(include_border):
                yield y, x

    def y_range(self, include_border=False):
        b = int(include_border)
        return range(-b, self.height + b)

    def x_range(self, include_border=False):
        b = int(include_border)
        return range(-b, self.width + b)

    def add_node(self, y, x, value):
        coords = Coords(y, x)
        self.grid[coords] = self.Node(self, coords, value)

    def add_border(self, symbol):
        self.has_border = True
        for y in self.y_range(True):
            self.add_node(y, -1, symbol)
            self.add_node(y, self.width, symbol)
        for x in self.x_range(True):
            self.add_node(-1, x, symbol)
            self.add_node(self.height, x, symbol)

    def get_all_coords(self):
        for y, x in self.yx_range():
            yield Coords(y, x)

    def get_all_nodes(self):
        for coords in self.get_all_coords():
            yield self.node(coords)

    def get_all_values(self):
        for coords in self.get_all_coords():
            yield self.value(coords)

    def get_all_items(self):
        for coords in self.get_all_coords():
            yield coords, self.value(coords)

    def get_row_values(self, y):
        return [self.value(Coords(y, x)) for x in self.x_range()]

    def get_column_values(self, x):
        return [self.value(Coords(y, x)) for y in self.y_range()]

    def rotate_counterclockwise(self):
        # doesn't work with border
        old_grid = self.grid
        self.grid = dict()
        for y, x in self.yx_range():
            node = old_grid[Coords(y, x)]
            self.add_node(self.width - 1 - x, y, node.value)
        self.width, self.height = self.height, self.width

    def rotate_clockwise(self):
        for _ in range(3):
            self.rotate_counterclockwise()

    def flip_horizontally(self):
        old_grid = self.grid
        self.grid = dict()
        for y, x in self.yx_range():
            node = old_grid[Coords(y, x)]
            self.add_node(y, self.width - 1 - x, node)

    def node(self, coords) -> Node:
        return self.grid[coords]

    def value(self, coords):
        return self.node(coords).value

    def row(self, row_index):
        return ''.join([str(self.value(Coords(row_index, x))) for x in self.x_range()])

    def find_first(self, value) -> Coords:
        for c, v in self.get_all_items():
            if value == v:
                return c

    def set_value(self, coords, value):
        self.node(coords).value = value

    def __str__(self):
        s = ''
        for y in self.y_range():
            s += self.row(y) + '\n'
        return s

    def count(self, symbol):
        return list(self.get_all_values()).count(symbol)

    def apply_to_all(self, f):
        new_grid = dict()
        for node in self.get_all_nodes():
            new_grid[node.coords] = OldGrid.Node(self, node.coords, f(node))

        if self.has_border:
            symbol = self.value(Coords(-1, -1))
            self.grid = new_grid
            self.add_border(symbol)
        else:
            self.grid = new_grid


class AdaptiveGrid:
    def __init__(self, empty_symbol, is_pos_y_down=True):
        self.grid = dict()
        self.low = Coords(0, 0)
        self.high = Coords(0, 0)
        self.empty_symbol = empty_symbol
        self.is_pos_y_down = is_pos_y_down

    def set(self, coords, value):
        self.grid[coords] = value
        self.low = Coords.pairwise_min(self.low, coords)
        self.high = Coords.pairwise_max(self.high, coords)

    def get(self, coords):
        if coords in self.grid:
            return self.grid[coords]
        return self.empty_symbol

    def __str__(self):
        s = ''
        for y in range(self.low.y, self.high.y + 1):
            row = ''
            for x in range(self.low.x, self.high.x + 1):
                row += str(self.get(Coords(y, x)))
            row += '\n'
            if self.is_pos_y_down:
                s += row
            else:
                s = row + s
        s += '\n'
        return s

    def all_coords(self):
        for y in range(self.low.y, self.high.y + 1):
            for x in range(self.low.x, self.high.x + 1):
                yield Coords(y, x)


def sign(x):
    if x == 0:
        return 0
    if x > 0:
        return 1
    return -1


def integers_from(x):
    return count(x)


def fast_pow(base, exponent, mod=None, neutral_element=None):
    if neutral_element is None and isinstance(base, int):
        neutral_element = 1
    if exponent == 0:
        return neutral_element
    if exponent == 1:
        return base
    if exponent % 2 == 1:
        return base * fast_pow(base, exponent - 1, mod, neutral_element)

    x = fast_pow(base, exponent // 2, mod)
    if mod is not None:
        x %= mod
    return x * x


def extract_numbers(line):
    return [int(m) for m in re.findall('-?[0-9]+', line)]


def is_number(x):
    return x.lstrip("-").isnumeric()
