from my_tools import *


def add_edge_to_set(s, edge):
    edge = edge.replace('.', '0').replace('#', '1')
    s.set(int(edge, 2))


def add_edge_and_reverse_to_set(s, edge):
    add_edge_to_set(s, edge)
    add_edge_to_set(s, edge[::-1])


def main():
    # blocks = get_blocks_of_lines('example.txt')
    blocks = get_blocks_of_lines('input.txt')

    tiles = dict()
    for block in blocks:
        title, rest = block[0], block[1:]
        title = int(title[5:-1])
        tiles[title] = rest

    edges = dict()
    for name, tile in tiles.items():
        e = set()
        add_edge_and_reverse_to_set(e, tile[0])
        add_edge_and_reverse_to_set(e, tile[-1])
        add_edge_and_reverse_to_set(e, ''.join([x[0] for x in tile]))
        add_edge_and_reverse_to_set(e, ''.join([x[-1] for x in tile]))
        edges[name] = e

    edge_counts = dict()
    for edge_set in edges.values():
        for edge in edge_set:
            if edge not in edge_counts.keys():
                edge_counts[edge] = 0
            edge_counts[edge] += 1

    tile_matches = dict()
    for name, edge_set in edges.items():
        tile_matches[name] = 0
        for edge in edge_set:
            if edge_counts[edge] > 1:
                tile_matches[name] += 1

    score = 1
    for name, count in tile_matches.items():
        if count == 4:
            score *= name
    print(score)


if __name__ == '__main__':
    print()
    main()
