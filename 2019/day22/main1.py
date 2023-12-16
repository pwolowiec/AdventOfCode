from my_tools import *


def full_deal(cards, number):
    new_cards = [0 for _ in cards]
    for i, card in enumerate(cards):
        new_cards[(i * number) % len(cards)] = card
    return new_cards


def full_cut(cards, number):
    return cards[number:] + cards[:number]


def full_reverse(cards):
    return cards[::-1]


def main():
    lines, no_of_cards = get_lines('example.txt'), 10  # Result: 0 3 6 9 2 5 8 1 4 7
    # lines, no_of_cards = get_lines('example2.txt'), 10  # Result: 3 0 7 4 1 8 5 2 9 6
    # lines, no_of_cards = get_lines('example3.txt'), 10  # Result: 6 3 0 7 4 1 8 5 2 9
    # lines, no_of_cards = get_lines('example4.txt'), 10  # Result: 9 2 5 8 1 4 7 0 3 6
    # lines, no_of_cards = get_lines('example5.txt'), 7
    # lines, no_of_cards = get_lines('input.txt'), 10007

    cards = list(range(no_of_cards))
    print(cards)
    for line in lines:
        if line == 'deal into new stack':
            cards = full_reverse(cards)
        elif line.startswith('cut '):
            cards = full_cut(cards, int(line[4:]))
        elif line.startswith('deal'):
            cards = full_deal(cards, int(line[20:]))
        print(cards)
    print()

    # print(cards.index(2019))


if __name__ == '__main__':
    print()
    main()
