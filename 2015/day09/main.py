import math

from my_tools import *
import re
import itertools


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    locations = set()
    distances = dict()

    for line in lines:
        a, b, d = re.split(" to | = ", line)
        locations.add(a)
        locations.add(b)
        distances[(a, b)] = int(d)
        distances[(b, a)] = int(d)

    min_distance = math.inf
    max_distance = 0
    for permutation in itertools.permutations(locations):
        distance = 0
        for a1, b1 in zip(permutation, permutation[1:]):
            distance += distances[(a1, b1)]
        min_distance = min(min_distance, distance)
        max_distance = max(max_distance, distance)

    print(min_distance)
    print(max_distance)


if __name__ == '__main__':
    print()
    main()
