from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    data = process_lines(lines[2:])

    # print(part1(data))
    print(part2(data))


def process_lines(lines):
    data = []
    for line in lines:
        elems = list(filter(None, line.split(' ')))
        x, y = extract_numbers(elems[0])
        data.append({
            'x': x,
            'y': y,
            'size': int(elems[1][:-1]),
            'used': int(elems[2][:-1]),
            'avail': int(elems[3][:-1]),
            'use': int(elems[4][:-1])
        })
    return data


def part1(data):
    viable = 0
    for a in data:
        for b in data:
            if a['used'] != 0 and a != b and a['used'] <= b['avail']:
                viable += 1
    return viable


def part2(data):
    grid = AdaptiveGrid(' ')
    for a in data:
        coords = Coords(a['y'], a['x'])
        if a['avail'] > 30:
            symbol = '_'
        elif a['used'] > 100:
            symbol = '#'
        else:
            symbol = '.'
        grid.set(coords, symbol)
    print(grid)

    answer = 0
    answer += len('..........') + len('..........................') + 6
    answer += 5 * len('................................')
    return answer


if __name__ == '__main__':
    print()
    main()
