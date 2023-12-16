def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line.strip() for line in lines]


def letter_to_number(letter, letter_for_1):
    return ord(letter) - ord(letter_for_1) + 1


def calculate_round_score(their_move, your_move):
    relative_score = (your_move - their_move) % 3

    if relative_score == 0:
        return your_move + 3
    elif relative_score == 1:
        return your_move + 6
    else:
        return your_move


def main():
    lines = get_input('input2.txt')

    moves = [{'their_move': letter_to_number(line[0], 'A'), 'your_move': letter_to_number(line[-1], 'X')}
             for line in lines]

    score = 0
    for move in moves:
        score += calculate_round_score(**move)

    print(score)


if __name__ == '__main__':
    main()
