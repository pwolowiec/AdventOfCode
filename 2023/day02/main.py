from my_tools import *


def process_lines(lines):
    games = [[]]
    for line in lines:
        game = []
        _, line = line.split(': ')
        for turn in line.split('; '):
            hand = {'red': 0, 'green': 0, 'blue': 0}
            for cubes in turn.split(', '):
                number, color = cubes.split(' ')
                hand[color] = int(number)
            game.append(hand)
        games.append(game)
    return games


def part1(games):
    total = 0
    for value, game in enumerate(games):
        for turn in game:
            if turn['red'] > 12 or turn['green'] > 13 or turn['blue'] > 14:
                value = 0
        total += value
    return total


def part2(games):
    total = 0
    for game in games:
        red, green, blue = 0, 0, 0
        for turn in game:
            red = max(red, turn['red'])
            green = max(green, turn['green'])
            blue = max(blue, turn['blue'])
        total += red * green * blue
    return total


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    games = process_lines(lines)

    print(part1(games))
    print(part2(games))

    # for line in lines:
    #     print(line)
    #
    # print()
    #
    # for i, game in enumerate(games):
    #     print(f'Game {i}:')
    #     for turn in game:
    #         print(' ' + str(turn))


if __name__ == '__main__':
    print()
    main()
