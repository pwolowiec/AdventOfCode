from my_tools import *


def main():
    # lines, steps = get_lines('example.txt'), 6
    # lines, steps = get_lines('example.txt'), 10
    # lines, steps = get_lines('example.txt'), 50
    # lines, steps = get_lines('example.txt'), 100
    # lines, steps = get_lines('example.txt'), 500
    # lines, steps = get_lines('example.txt'), 1000
    # lines, steps = get_lines('example.txt'), 5000
    # lines, steps = get_lines('example2.txt'), 100
    # lines, steps = get_lines('input.txt'), 64
    lines, steps = get_lines('input.txt'), 26501365

    # full_count = [42, 39]
    # full_count = [13, 15]
    full_count = [7584, 7523]

    # print(part1(lines, steps))
    # print(part2_naive(lines, steps))
    print(part2(lines, steps, full_count))


def part1(lines, steps):
    grid = OldGrid(lines)
    grid.add_border('#')
    starting_coords = grid.find_first('S')
    places = set()
    places.add(starting_coords)
    for _ in range(steps):
        new_places = set()
        for place in places:
            for neighbour in place.four_neighbours():
                if grid.value(neighbour) != '#':
                    new_places.add(neighbour)
        places = new_places
    return len(places)


def part2_naive(lines, steps):
    grid = OldGrid(lines)
    size = grid.width
    starting_coords = grid.find_first('S')
    places = set()
    places.add(starting_coords)
    for _ in range(steps):
        new_places = set()
        for place in places:
            for neighbour in place.four_neighbours():
                if grid.value(neighbour % size) != '#':
                    new_places.add(neighbour)
        places = new_places
    return len(places)


def part2(lines, steps, full_count):
    grid = OldGrid(lines)
    grid.add_border('#')
    size = grid.width
    start_coords = grid.find_first('S')

    spaces_from = get_spaces_from(grid, full_count, start_coords)

    meta_size = (steps // size) + 1

    total = 0
    for y in range(-meta_size, meta_size + 1):
        print(f'{y}/{meta_size}')
        spaces, _ = get_space_for_meta_grid(Coords(y, 0), spaces_from, start_coords, size, steps)
        total += spaces
        for x in range(abs(y) - meta_size, 0):
            spaces, is_full = get_space_for_meta_grid(Coords(y, x), spaces_from, start_coords, size, steps)
            total += spaces
            if is_full:
                total_left = -x - 1
                odd_left = (total_left + 1) // 2
                even_left = total_left // 2
                odd_spaces, _ = get_space_for_meta_grid(Coords(y, -1), spaces_from, start_coords, size, steps)
                even_spaces, _ = get_space_for_meta_grid(Coords(y, -2), spaces_from, start_coords, size, steps)
                total += odd_left * odd_spaces + even_left * even_spaces
                break
        for x in range(meta_size - abs(y), 0, -1):
            spaces, is_full = get_space_for_meta_grid(Coords(y, x), spaces_from, start_coords, size, steps)
            total += spaces
            if is_full:
                total_left = x - 1
                odd_left = (total_left + 1) // 2
                even_left = total_left // 2
                odd_spaces, _ = get_space_for_meta_grid(Coords(y, 1), spaces_from, start_coords, size, steps)
                even_spaces, _ = get_space_for_meta_grid(Coords(y, 2), spaces_from, start_coords, size, steps)
                total += odd_left * odd_spaces + even_left * even_spaces
                break

    #         print(meta_coords, coords, distance, x)
    #
    # print(grid)
    # print(meta_size)
    #
    # for k, v in spaces_from.items():
    #     print(k, v)
    #
    # for meta_coords in Coords.nine_neighbour_directions():
    #     coords, distance = get_data_from_super_coords(size, start_coords, meta_coords)
    #     print(meta_coords, coords, distance)

    return total


def get_space_for_meta_grid(meta_coords, spaces_from, start_coords, size, steps):
    coords, distance = get_data_from_super_coords(size, start_coords, meta_coords)
    spaces, is_full = get_spaces_after_steps(spaces_from[coords], steps - distance)
    return spaces, is_full


def get_spaces_from(grid, full_count, starting_coords):
    size = grid.width
    spaces_from = dict()
    for coords in [
        Coords(0, 0),
        Coords(size - 1, 0),
        Coords(size - 1, size - 1),
        Coords(0, size - 1),
        Coords(starting_coords.y, 0),
        Coords(starting_coords.y, size - 1),
        Coords(0, starting_coords.x),
        Coords(size - 1, starting_coords.x),
        Coords(starting_coords.y, starting_coords.x)
    ]:
        spaces_from[coords] = get_space_count(full_count, grid, coords)
    return spaces_from


def get_space_count(full_count, grid, start):
    places = set()
    places.add(start)
    spaces_count = [1]
    is_done = [False, False]
    offset = start.x + start.y
    for i in integers_from(1):
        new_places = set()
        for place in places:
            for neighbour in place.four_neighbours():
                if grid.value(neighbour) != '#':
                    new_places.add(neighbour)
        places = new_places
        current_count = len(places)
        spaces_count.append(current_count)
        index = (i + offset) % 2
        if current_count == full_count[index]:
            is_done[index] = True
        if all(is_done):
            break
    return spaces_count


def get_data_from_super_coords(size, s_coords, meta_coords):
    def get_data_from_axis(meta, starting, when0):
        distance = 0
        if meta == 0:
            coord = when0
        elif meta > 0:
            coord = 0
            distance += size - starting
            distance += size * (abs(meta) - 1)
        else:
            coord = size - 1
            distance += starting + 1
            distance += size * (abs(meta) - 1)
        return distance, coord

    dy, y = get_data_from_axis(meta_coords.y, s_coords.x, s_coords.y)
    dx, x = get_data_from_axis(meta_coords.x, s_coords.y, s_coords.x)
    return Coords(y, x), dy + dx


def get_spaces_after_steps(spaces, steps):
    if steps < 0:
        return 0, False
    if steps < len(spaces):
        return spaces[steps], False
    if (steps - len(spaces)) % 2 == 0:
        return spaces[-2], True
    return spaces[-1], True


if __name__ == '__main__':
    print()
    main()
