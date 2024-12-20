from my_tools import *


def get_edge_value(edge):
    return int(edge.replace('.', '0').replace('#', '1'), 2)


def add_edge_to_set(s, edge):
    edge_value = get_edge_value(edge)
    s.set(edge_value)


def add_edge_and_reverse_to_set(s, edge):
    add_edge_to_set(s, edge)
    add_edge_to_set(s, edge[::-1])


def get_bottom_edge_value(tile):
    bottom_edge = ''.join([tile.grid[Coords(0, x)] for x in range(tile.width)])
    return get_edge_value(bottom_edge)


def is_bottom_edge_matched(tile, edge_counts):
    return edge_counts[get_bottom_edge_value(tile)] > 1


def prepare_corner_tile(corner_tile, edge_counts):
    if is_bottom_edge_matched(corner_tile, edge_counts):
        corner_tile.rotate_clockwise()
        corner_tile.rotate_clockwise()
    while not is_bottom_edge_matched(corner_tile, edge_counts):
        corner_tile.rotate_clockwise()
    corner_tile.rotate_clockwise()


def get_edge_counts(edges):
    edge_counts = dict()
    for edge_set in edges.values():
        for edge in edge_set:
            if edge not in edge_counts.keys():
                edge_counts[edge] = 0
            edge_counts[edge] += 1
    return edge_counts


def get_corner_tile_name(edge_counts, edges):
    tile_matches = dict()
    for name, edge_set in edges.items():
        tile_matches[name] = 0
        for edge in edge_set:
            if edge_counts[edge] > 1:
                tile_matches[name] += 1

    for name, count in tile_matches.items():
        if count == 4:
            return name


def does_bottom_edge_match(stationary_tile, test_tile):
    return get_bottom_edge_value(stationary_tile) == get_bottom_edge_value(test_tile)


def can_make_bottom_edges_match(stationary_tile, test_tile):
    for _1 in range(2):
        for _2 in range(4):
            if does_bottom_edge_match(stationary_tile, test_tile):
                return True
            test_tile.rotate_clockwise()
        test_tile.flip_horizontally()
    return False


def find_and_prepare_matching_tile(current_tile, unused_tile_names, tiles):
    for name in unused_tile_names:
        tile: OldGrid = tiles[name]
        if can_make_bottom_edges_match(current_tile, tile):
            tile.rotate_clockwise()
            tile.rotate_clockwise()
            tile.flip_horizontally()
            return name


def rotate_list_counterclockwise(left_edge_list, tiles):
    for name in left_edge_list:
        tiles[name].rotate_counterclockwise()
    return left_edge_list


def find_dragons(super_grid):
    dragon_count = 0
    grid = super_grid.grid
    dragon = ['                  # ',
              '#    ##    ##    ###',
              ' #  #  #  #  #  #   ']
    dragon_height = len(dragon)
    dragon_width = len(dragon[0])
    for y in range(super_grid.height - dragon_height + 1):
        for x in range(super_grid.width - dragon_width + 1):
            coords = Coords(y, x)
            if is_there_a_dragon(coords, dragon, dragon_height, dragon_width, grid):
                dragon_count += 1
    return dragon_count


def is_there_a_dragon(coords, dragon, dragon_height, dragon_width, grid):
    for dragon_y in range(dragon_height):
        for dragon_x in range(dragon_width):
            dragon_coords = Coords(dragon_y, dragon_x)
            if dragon[dragon_y][dragon_x] == '#' and grid[coords + dragon_coords] != '#':
                return False
    return True


def main():
    # blocks = get_blocks_of_lines('example.txt')
    blocks = get_blocks_of_lines('input.txt')

    tiles = get_tiles(blocks)
    edges = get_edges(tiles)
    edge_counts = get_edge_counts(edges)

    convert_tiles_to_grids(tiles)

    corner_tile_name = get_corner_tile_name(edge_counts, edges)
    corner_tile = tiles[corner_tile_name]
    prepare_corner_tile(corner_tile, edge_counts)

    unused_tile_names = set(tiles.keys()) - {corner_tile_name}

    left_edge_list = get_left_edge_list(corner_tile_name, edge_counts, tiles, unused_tile_names)
    top_edge_list = rotate_list_counterclockwise(left_edge_list, tiles)

    all_tiles = get_all_tiles(edge_counts, tiles, top_edge_list, unused_tile_names)
    all_tiles.reverse()

    super_grid = get_super_grid(all_tiles, tiles, corner_tile.height, corner_tile.width)

    dragon_size = 15
    max_dragon_count = get_max_dragon_count(super_grid)

    total_waves = 0
    for _, value in super_grid.get_all_items():
        if value == '#':
            total_waves += 1

    print(total_waves - max_dragon_count * dragon_size)


def get_max_dragon_count(super_grid):
    max_dragon_count = 0
    for _1 in range(2):
        for _2 in range(4):
            max_dragon_count = max(max_dragon_count, find_dragons(super_grid))
            super_grid.rotate_clockwise()
        super_grid.flip_horizontally()
    return max_dragon_count


def get_super_grid(all_tile_names, tiles, tile_height, tile_width):
    super_grid_str = []
    for row in all_tile_names:
        for y in range(1, tile_height - 1):
            super_row = ''
            for name in row:
                tile = tiles[name]
                for x in range(1, tile_width - 1):
                    super_row += tile.grid[Coords(y, x)]
            super_grid_str.insert(0, super_row)
    super_grid = OldGrid(super_grid_str)
    return super_grid


def get_all_tiles(edge_counts, tiles, top_edge_list, unused_tile_names):
    transposed_all_tiles = []
    for top_tile_name in top_edge_list:
        column = [top_tile_name]
        current_tile_name = top_tile_name
        while is_bottom_edge_matched(tiles[current_tile_name], edge_counts):
            next_tile_name = find_and_prepare_matching_tile(tiles[current_tile_name], unused_tile_names, tiles)
            unused_tile_names.remove(next_tile_name)
            column.append(next_tile_name)
            current_tile_name = next_tile_name
        transposed_all_tiles.append(column)

    all_tiles = [[x[i] for x in transposed_all_tiles] for i in range(len(transposed_all_tiles[0]))]
    return all_tiles


def get_left_edge_list(corner_tile_name, edge_counts, tiles, unused_tile_names):
    left_edge_list = [corner_tile_name]
    current_tile_name = corner_tile_name
    while is_bottom_edge_matched(tiles[current_tile_name], edge_counts):
        next_tile_name = find_and_prepare_matching_tile(tiles[current_tile_name], unused_tile_names, tiles)
        unused_tile_names.remove(next_tile_name)
        left_edge_list.append(next_tile_name)
        current_tile_name = next_tile_name
    return left_edge_list


def get_tiles(blocks):
    tiles = dict()
    for block in blocks:
        title, rest = block[0], block[1:]
        title = int(title[5:-1])
        tiles[title] = rest
    return tiles


def get_edges(tiles):
    edges = dict()
    for name, tile in tiles.items():
        e = set()
        add_edge_and_reverse_to_set(e, tile[0])
        add_edge_and_reverse_to_set(e, tile[-1])
        add_edge_and_reverse_to_set(e, ''.join([x[0] for x in tile]))
        add_edge_and_reverse_to_set(e, ''.join([x[-1] for x in tile]))
        edges[name] = e
    return edges


def convert_tiles_to_grids(tiles):
    for name in tiles.keys():
        tiles[name] = OldGrid(tiles[name])


if __name__ == '__main__':
    print()
    main()
