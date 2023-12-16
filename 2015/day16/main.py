from my_tools import *


def extract_properties(text):
    properties = dict()
    for line in text:
        name, value = line.split(': ')
        properties[name] = int(value)
    return properties


def extract_aunts(text):
    aunts = []
    for line in text:
        line = line[line.find(':') + 2:]
        aunt = extract_properties(line.split(', '))
        aunts.append(aunt)
    return aunts


def aunt_matches_part1(aunt, properties):
    for name, value in aunt.items():
        if properties[name] != value:
            return False
    return True


def aunt_matches_part2(aunt, properties):
    greater_than = ['cats', 'trees']
    fewer_than = ['pomeranians', 'goldfish']
    for name, value in aunt.items():
        if name in greater_than:
            if value <= properties[name]:
                return False
        elif name in fewer_than:
            if value >= properties[name]:
                return False
        else:
            if value != properties[name]:
                return False

    return True


def main():
    properties = get_lines('example.txt')
    aunts = get_lines('input.txt')

    properties = extract_properties(properties)
    aunts = extract_aunts(aunts)

    for i, aunt in enumerate(aunts):
        if aunt_matches_part1(aunt, properties):
            print(f'Part 1: {i + 1}')
        if aunt_matches_part2(aunt, properties):
            print(f'Part 2: {i + 1}')


if __name__ == '__main__':
    print()
    main()
