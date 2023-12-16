import sys
from my_tools import *

sys.path.append('../../../AdventOfCode')

print()


def f(x):
    return (x * (x + 1)) // 2


def coords_in_bound(coords, lower_bound, upper_bound):
    return lower_bound.y <= coords.y <= upper_bound.y and lower_bound.x <= coords.x <= upper_bound.x


# lines = get_input('example.txt')
lines = get_lines('input.txt')

end_x, end_y = lines[0][15:].has_split(', y=')

start_coords = Coords(0, 0)
end_coords0 = Coords(end_y.has_split('..')[0], end_x.has_split('..')[0])
end_coords1 = Coords(end_y.has_split('..')[1], end_x.has_split('..')[1])

min_init_x = 0
while f(min_init_x) < end_coords0.x:
    min_init_x += 1
max_init_x = end_coords1.x

min_init_y = end_coords0.y
max_init_y = -end_coords0.y - 1

print(min_init_x, max_init_x)
print(min_init_y, max_init_y)
print()

count = 0
for init_velocity_y in range(min_init_y, max_init_y + 1):
    for init_velocity_x in range(min_init_x, max_init_x + 1):
        velocity = Coords(init_velocity_y, init_velocity_x)
        position = start_coords
        while position.y >= end_coords0.y and position.x <= end_coords1.x:
            if coords_in_bound(position, end_coords0, end_coords1):
                count += 1
                break
            position += velocity
            if velocity.x == 0:
                velocity += Coords(-1, 0)
            else:
                velocity += Coords(-1, -1)

print()
print(count)
