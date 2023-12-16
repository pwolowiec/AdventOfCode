from my_tools import *


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    position = [int(lines[0][-1]), int(lines[1][-1])]

    score = [0, 0]

    die_rolls = 0
    player_index = 0

    while True:
        die_sum = 0
        for _ in range(3):
            die_rolls += 1
            die_value = (die_rolls - 1) % 100 + 1
            die_sum += die_value

        position[player_index] = (position[player_index] + die_sum - 1) % 10 + 1
        score[player_index] += position[player_index]

        if score[player_index] >= 1000:
            print(score[1 - player_index], die_rolls)
            print(score[1 - player_index] * die_rolls)
            return
        player_index = 1 - player_index


if __name__ == '__main__':
    print()
    main()
