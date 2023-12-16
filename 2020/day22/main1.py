from my_tools import *


def main():
    # blocks = get_blocks_of_lines('example.txt')
    blocks = get_blocks_of_lines('input.txt')

    cards1 = list(map(int, blocks[0][1:]))
    cards2 = list(map(int, blocks[1][1:]))

    while len(cards1) > 0 and len(cards2) > 0:
        card1 = cards1.pop(0)
        card2 = cards2.pop(0)
        if card1 > card2:
            cards1.append(card1)
            cards1.append(card2)
        else:
            cards2.append(card2)
            cards2.append(card1)

    winning_cards = cards1 + cards2
    total = sum([(len(winning_cards) - i) * card for i, card in enumerate(winning_cards)])

    print(winning_cards)
    print(total)


if __name__ == '__main__':
    print()
    main()
