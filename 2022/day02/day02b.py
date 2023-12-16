def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line.strip() for line in lines]


def letter_to_number(letter, letter_for_0):
    return ord(letter) - ord(letter_for_0)


def calculate_round_score(their_move, victory):
    your_move = (their_move + victory) % 3
    if your_move == 0:
        your_move = 3

    return your_move + 3 * (victory + 1)


def main():
    lines = get_input('input2.txt')

    moves = [{'their_move': letter_to_number(line[0], 'A') + 1, 'victory': letter_to_number(line[-1], 'X') - 1}
             for line in lines]

    score = 0
    for move in moves:
        score += calculate_round_score(**move)

    print(score)


if __name__ == '__main__':
    main()
