from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    # print(part1(lines))
    print(part2(lines))


def part1(lines):
    total = 0
    for line in lines:
        for match in re.finditer('mul\(([0-9]+),([0-9]+)\)', line):
            total += extract_mul(match)
    return total


def extract_mul(match):
    a, b = match.groups()
    a, b = int(a), int(b)
    return a * b


def part2(lines):
    events = []
    for line in lines:
        for match in re.finditer(r"(mul\(([0-9]+),([0-9]+)\))|(do\(\))|(don't\(\))", line):
            if match.groups()[3]:
                events.append('do')
            elif match.groups()[4]:
                events.append('dont')
            else:
                events.append((int(match.groups()[1]), int(match.groups()[2])))
    enabled = True
    total = 0
    for event in events:
        if event == 'do':
            enabled = True
        elif event == 'dont':
            enabled = False
        elif enabled:
            total += event[0] * event[1]

    return total


if __name__ == '__main__':
    print()
    main()
