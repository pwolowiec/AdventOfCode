from my_tools import *


def main():
    # lines, start_arrow = get_lines('example.txt'), '>'
    lines, start_arrow = get_lines('input.txt'), 'v'

    grid = OldGrid(lines)
    grid.add_border('#')

    start = (Coords(0, 0), Coords.from_arrow(start_arrow))
    print(evaluate(grid, start))

    best = 0
    for y in grid.y_range():
        best = max(best, evaluate(grid, (Coords(y, -1), Coords.from_arrow('>'))))
        best = max(best, evaluate(grid, (Coords(y, grid.width), Coords.from_arrow('<'))))
    for x in grid.x_range():
        best = max(best, evaluate(grid, (Coords(-1, x), Coords.from_arrow('v'))))
        best = max(best, evaluate(grid, (Coords(grid.height, x), Coords.from_arrow('^'))))
    print(best - 1)


def evaluate(grid, start):
    queue = [start]
    visited = set()
    while len(queue) > 0:
        light = queue.pop()
        if light in visited:
            continue
        visited.add(light)

        position, direction = light

        new_position = position + direction
        if grid.value(new_position) == '/':
            queue.append((new_position, Coords(-direction.x, -direction.y)))
        elif grid.value(new_position) == '\\':
            queue.append((new_position, Coords(direction.x, direction.y)))
        elif grid.value(new_position) == '-' and direction.y != 0:
            queue.append((new_position, Coords(0, -1)))
            queue.append((new_position, Coords(0, 1)))
        elif grid.value(new_position) == '|' and direction.x != 0:
            queue.append((new_position, Coords(-1, 0)))
            queue.append((new_position, Coords(1, 0)))
        elif grid.value(new_position) == '#':
            pass
        else:
            queue.append((new_position, direction))
    s = set()
    for light in visited:
        s.add(light[0])
    return len(s)


if __name__ == '__main__':
    print()
    main()
