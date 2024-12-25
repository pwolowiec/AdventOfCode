from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    neighbours = defaultdict(list)
    for line in lines:
        a, b = line.split('-')
        neighbours[a].append(b)
        neighbours[b].append(a)

    # print(part1(neighbours))
    print(part2(neighbours))


def part1(neighbours):
    t_triples = set()
    for a in neighbours.keys():
        if not a.startswith('t'):
            continue
        for i, b in enumerate(neighbours[a]):
            for c in neighbours[a][i + 1:]:
                if b in neighbours[c]:
                    t_triples.add(tuple(sorted([a, b, c])))
    l = len(t_triples)
    return l


def part2(neighbours):
    party = defaultdict(set)
    for a in neighbours.keys():
        for i, b in enumerate(neighbours[a]):
            for c in neighbours[a][i + 1:]:
                if b not in neighbours[c]:
                    continue
                t = sorted([a, b, c])
                party[tuple(t[:-1])].add(t[-1])

    while True:
        new_party = defaultdict(set)
        for a, a_neighbours in party.items():
            a_neighbours = list(a_neighbours)
            for i, b in enumerate(a_neighbours):
                for c in a_neighbours[i + 1:]:
                    if b not in neighbours[c]:
                        continue
                    t = sorted(list(a) + [b, c])
                    new_party[tuple(t[:-1])].add(t[-1])
        if len(new_party) == 0:
            break
        party = new_party

    new_party = list()
    for a, a_neighbours in party.items():
        for b in a_neighbours:
            new_party.append(sorted(list(a) + [b]))
    return ','.join(new_party[0])


if __name__ == '__main__':
    print()
    main()
