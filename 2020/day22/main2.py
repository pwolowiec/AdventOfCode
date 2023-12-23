from functools import cache

from my_tools import *


def was_played(used, cards1, cards2):
    cards = tuple(cards1 + [-1] + cards2)
    if cards in used:
        return True
    else:
        used.set(cards)
        return False


@cache
def does_player1_win(cards1, cards2):
    cards1 = list(cards1)
    cards2 = list(cards2)
    any_changes = modify_cards(cards1, cards2)
    if any_changes:
        return does_player1_win(tuple(cards1), tuple(cards2))

    highest = max(cards1 + cards2)
    if highest in cards1 and highest >= len(cards1):
        return True

    used = set()
    while len(cards1) > 0 and len(cards2) > 0:
        if was_played(used, cards1, cards2):
            return True

        card1 = cards1.pop(0)
        card2 = cards2.pop(0)

        if len(cards1) >= card1 and len(cards2) >= card2:
            did_1_win = does_player1_win(tuple(cards1[:card1]), tuple(cards2[:card2]))
        else:
            did_1_win = card1 > card2

        if did_1_win:
            cards1.append(card1)
            cards1.append(card2)
        else:
            cards2.append(card2)
            cards2.append(card1)

    return len(cards1) > 0


def modify_cards(cards1, cards2):
    cards = cards1 + cards2
    cards.sort()
    total_count = len(cards)
    d = dict()
    x = 100
    any_changes = False
    for card in cards:
        if card >= total_count - 1:
            d[card] = x
            x += 1
        else:
            d[card] = card
    for i in range(len(cards1)):
        cards1[i] = d[cards1[i]]
    for i in range(len(cards2)):
        cards2[i] = d[cards2[i]]
    return any_changes


def main():
    # blocks = get_blocks_of_lines('example.txt')
    # blocks = get_blocks_of_lines('example2.txt')
    blocks = get_blocks_of_lines('input.txt')

    cards1 = list(map(int, blocks[0][1:]))
    cards2 = list(map(int, blocks[1][1:]))

    used = set()
    while len(cards1) > 0 and len(cards2) > 0:
        if was_played(used, cards1, cards2):
            return True

        card1 = cards1.pop(0)
        card2 = cards2.pop(0)
        if len(cards1) >= card1 and len(cards2) >= card2:
            did_1_win = does_player1_win(tuple(cards1[:card1]), tuple(cards2[:card2]))
        else:
            did_1_win = card1 > card2

        if did_1_win:
            cards1.append(card1)
            cards1.append(card2)
        else:
            cards2.append(card2)
            cards2.append(card1)

    print(cards1)
    print(sum([(len(cards1) - i) * card for i, card in enumerate(cards1)]))
    print()
    print(cards2)
    print(sum([(len(cards2) - i) * card for i, card in enumerate(cards2)]))


if __name__ == '__main__':
    print()
    main()
