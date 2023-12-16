import sys
from my_tools import *

sys.path.append('../../../AdventOfCode')

print()


def f(x):
    return (x * (x + 1)) // 2


# lines = get_input('example.txt')
lines = get_lines('input.txt')

end_x, end_y = lines[0][15:].has_split(', y=')

end_coords0 = Coords(end_y.has_split('..')[0], end_x.has_split('..')[0])
end_coords1 = Coords(end_y.has_split('..')[1], end_x.has_split('..')[1])

max_acceptable_y = -end_coords0.y - 1
height = f(max_acceptable_y)
print(height)
