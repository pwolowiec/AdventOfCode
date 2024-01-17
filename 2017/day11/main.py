from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    for line in lines:
        print(solve(line))


def solve(line):
    total = {'n': 0, 'ne': 0, 'nw': 0, 's': 0, 'sw': 0, 'se': 0}
    furthest = 0
    for c in line.split(','):
        total[c] += 1
        furthest = max(furthest, get_distance(total))
    return get_distance(total), furthest


def get_distance(total):
    n = total['n'] - total['s']
    nw = total['nw'] - total['se']
    ne = total['ne'] - total['sw']
    x = min(nw, ne)
    nw, n, ne = nw - x, n + x, ne - x
    we = nw + ne
    if n * we > 0:
        return abs(n + we)
    else:
        return max(abs(n), abs(we))


if __name__ == '__main__':
    print()
    main()
