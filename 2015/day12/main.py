import collections.abc

from my_tools import *
import re
import json


def part1(doc):
    if isinstance(doc, list):
        return sum(map(part1, doc))
    if isinstance(doc, dict):
        return sum(map(part1, doc.values()))
    if isinstance(doc, int):
        return doc
    return 0


def part2(doc):
    if isinstance(doc, list):
        return sum(map(part2, doc))
    if isinstance(doc, dict):
        if "red" in doc.values():
            return 0
        return sum(map(part2, doc.values()))
    if isinstance(doc, int):
        return doc
    return 0


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    for line in lines:
        doc = json.loads(line)
        print(part1(doc))
        print(part2(doc))


if __name__ == '__main__':
    print()
    main()

# 166609 is too high
