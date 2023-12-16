import sys
from math import ceil, floor

from my_tools import *

# sys.path.append('../../../AdventOfCode')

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
    assert_fix('[[[[[9,8],1],2],3],4]', '[[[[0,9],2],3],4]')
    assert_fix('[7,[6,[5,[4,[3,2]]]]]', '[7,[6,[5,[7,0]]]]')
    assert_fix('[[6,[5,[4,[3,2]]]],1]', '[[6,[5,[7,0]]],3]')
    assert_fix('[[3,[2,[1,[7,3]]]],[6,[5,[4,[3,2]]]]]', '[[3,[2,[8,0]]],[9,[5,[7,0]]]]')

    assert_fix('[[[[[4,3],4],4],[7,[[8,4],9]]],[1,1]]', '[[[[0,7],4],[[7,8],[6,0]]],[8,1]]')

    assert Expression('[[1,2],[[3,4],5]]').magnitude() == 143
    assert Expression('[[[[0,7],4],[[7,8],[6,0]]],[8,1]]').magnitude() == 1384
    assert Expression('[[[[1,1],[2,2]],[3,3]],[4,4]]').magnitude() == 445
    assert Expression('[[[[3,0],[5,3]],[4,4]],[5,5]]').magnitude() == 791
    assert Expression('[[[[5,0],[7,4]],[5,5]],[6,6]]').magnitude() == 1137
    assert Expression('[[[[8,7],[7,7]],[[8,6],[7,7]]],[[[0,7],[6,6]],[8,7]]]').magnitude() == 3488
    assert Expression('[[[[6,6],[7,6]],[[7,7],[7,0]]],[[[7,7],[7,7]],[[7,8],[9,9]]]]').magnitude() == 4140

    # lines = get_input('example.txt')
    # lines = get_input('example2.txt')
    lines = get_lines('input.txt')

    expression = Expression(lines[0])
    for line in lines[1:]:
        print(expression)
        expression += Expression(line)
        expression.fix()
    print(expression)
    print()
    print(expression.magnitude())


def assert_fix(unfixed, fixed):
    assert str(Expression(unfixed).fix()) == fixed, str(Expression(unfixed).fix())


if __name__ == '__main__':
    main()
