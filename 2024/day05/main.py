from my_tools import *



def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    rules = set()
    updates = []
    for line in lines:
        n = extract_numbers(line)
        if '|' in line:
            rules.add(tuple(n))
        elif ',' in line:
            updates.append(n)

    print(part1(rules, updates))
    print(part2(rules, updates))


def is_valid(rules, update):
    for i, a in enumerate(update):
        for b in update[:i]:
            if (a,b) in rules:
                return False
    return True

def part1(rules, updates):
    total = 0
    for update in updates:
        if is_valid(rules, update):
            total += update[len(update) // 2]
    return total


def part2(rules, updates):
    total = 0
    for update in updates:
        if not is_valid(rules, update):
            total += ordered(rules, update)[len(update) // 2]
    return total


def ordered(rules, update):
    counts = {a: 0 for a in update}
    for a in update:
        for b in update:
            if (a,b) in rules:
                counts[a] += 1
    for k, v in counts.items():
        update[v] = k
    return update

if __name__ == '__main__':
    print()
    main()
