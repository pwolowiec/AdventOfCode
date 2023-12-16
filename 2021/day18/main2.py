from math import ceil, floor
from my_tools import *

print()


def find_split(data):
    count = 0
    for i in range(len(data)):
        if data[i] == '[':
            count += 1
        elif data[i] == ']':
            count -= 1
        elif data[i] == ',' and count == 0:
            return i


class Expression:
    def __init__(self, data, parent=None):
        self.value = None
        self.parent = parent
        if data[0] == '[':
            self.is_simple = False
            data = data[1:-1]
            split_index = find_split(data)
            self.left_child = Expression(data[:split_index], self)
            self.right_child = Expression(data[split_index + 1:], self)
        else:
            self.is_simple = True
            self.value = int(data)

    def __add__(self, other):
        return Expression(f'[{str(self)},{str(other)}]')

    def __str__(self):
        if self.is_simple:
            return str(self.value)
        return f'[{str(self.left_child)},{str(self.right_child)}]'

    def leftmost(self):
        if self.is_simple:
            return self
        return self.left_child.leftmost()

    def rightmost(self):
        if self.is_simple:
            return self
        return self.right_child.rightmost()

    def left(self):
        if self.parent is None:
            return None
        if self.parent.right_child == self:
            return self.parent.left_child.rightmost()
        return self.parent.left()

    def right(self):
        if self.parent is None:
            return None
        if self.parent.left_child == self:
            return self.parent.right_child.leftmost()
        return self.parent.right()

    def magnitude(self):
        if self.is_simple:
            return self.value
        return 3 * self.left_child.magnitude() + 2 * self.right_child.magnitude()

    def fix(self):
        while True:
            if self.has_exploded():
                continue
            if self.has_split():
                continue
            break

        return self

    def has_exploded(self, level=0):
        if self.is_simple:
            return False
        elif level == 4:
            self.explode()
            return True
        else:
            return self.left_child.has_exploded(level + 1) or self.right_child.has_exploded(level + 1)

    def explode(self):
        left = self.left()
        if left:
            left.value += self.left_child.value
        right = self.right()
        if right:
            right.value += self.right_child.value

        self.is_simple = True
        self.value = 0

    def has_split(self):
        if self.is_simple:
            if self.value > 9:
                self.split()
                return True
            return False
        return self.left_child.has_split() or self.right_child.has_split()

    def split(self):
        self.is_simple = False

        self.left_child = Expression(str(floor(self.value / 2)), self)
        self.right_child = Expression(str(ceil(self.value / 2)), self)


def main():
    # lines = get_input('example2.txt')
    lines = get_lines('input.txt')

    max_sum = 0
    for i in range(len(lines)):
        for j in range(len(lines)):
            exp = Expression(lines[i]) + Expression(lines[j])
            exp.fix()
            max_sum = max(max_sum, exp.magnitude())
    print(max_sum)


def assert_fix(unfixed, fixed):
    assert str(Expression(unfixed).fix()) == fixed, str(Expression(unfixed).fix())


if __name__ == '__main__':
    main()
