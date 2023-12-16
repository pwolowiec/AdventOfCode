from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    hands_and_bids = process_lines(lines)

    print(part1(hands_and_bids))
    print(part2(hands_and_bids))


def process_lines(lines):
    return [(line[:5], int(line[6:])) for line in lines]


def part1(hands_and_bids):
    hands_and_bids.sort(key=evaluate_hand_and_bit1)
    total = 0
    for i, (_, bid) in enumerate(hands_and_bids):
        total += (i + 1) * bid
    return total


def part2(hands_and_bids):
    hands_and_bids.sort(key=evaluate_hand_and_bit2)
    total = 0
    for i, (_, bid) in enumerate(hands_and_bids):
        total += (i + 1) * bid
    return total


def evaluate_hand_and_bit1(item):
    return evaluate_hand1(item[0])


def evaluate_hand_and_bit2(item):
    return evaluate_hand2(item[0])


def evaluate_hand1(hand: str):
    counts = {}
    for c in hand:
        counts[c] = 0
    for c in hand:
        counts[c] += 1
    counts = sorted(list(counts.values()), reverse=True)

    if counts[0] == 5:
        x = '6'
    elif counts[0] == 4:
        x = '5'
    elif counts[0] == 3 and counts[1] == 2:
        x = '4'
    elif counts[0] == 3:
        x = '3'
    elif counts[0] == 2 and counts[1] == 2:
        x = '2'
    elif counts[0] == 2:
        x = '1'
    else:
        x = '0'

    sortable_hand = x + (hand
                         .replace('A', 'E')
                         .replace('K', 'D')
                         .replace('Q', 'C')
                         .replace('J', 'B')
                         .replace('T', 'A'))

    return sortable_hand


def evaluate_hand2(hand: str):
    counts = {'J': 0}
    for c in hand:
        counts[c] = 0
    for c in hand:
        counts[c] += 1
    j = counts['J']
    counts['J'] = 0
    counts = sorted(list(counts.values()), reverse=True)

    counts[0] += j

    if counts[0] == 5:
        x = '6'
    elif counts[0] == 4:
        x = '5'
    elif counts[0] == 3 and counts[1] == 2:
        x = '4'
    elif counts[0] == 3:
        x = '3'
    elif counts[0] == 2 and counts[1] == 2:
        x = '2'
    elif counts[0] == 2:
        x = '1'
    else:
        x = '0'

    sortable_hand = x + (hand
                         .replace('A', 'E')
                         .replace('K', 'D')
                         .replace('Q', 'C')
                         .replace('T', 'A')
                         .replace('J', '1'))

    return sortable_hand


if __name__ == '__main__':
    print()
    main()
