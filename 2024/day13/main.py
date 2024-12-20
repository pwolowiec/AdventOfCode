from my_tools import *


def main():
    # blocks = get_blocks_of_lines('example.txt')
    blocks = get_blocks_of_lines('input.txt')

    games = [list(map(lambda line: Coords(*extract_numbers(line)), block)) for block in blocks]

    print(sum(map(part1, games)))
    print(sum(map(part2, games)))


def part1(game):
    # input seems to be linearly independent
    a, b, prize = game
    denominator = a.x * b.y - b.x * a.y
    nom1 = prize.x * b.y - prize.y * b.x
    nom2 = - prize.x * a.y + prize.y * a.x

    if nom1 % denominator != 0 or nom2 % denominator != 0:
        return 0
    count_a = nom1 // denominator
    count_b = nom2 // denominator
    if count_a < 0 or count_b < 0:
        return 0

    return count_a * 3 + count_b


def part2(game):
    return part1([game[0], game[1], game[2] + Coords(10000000000000, 10000000000000)])


if __name__ == '__main__':
    print()
    main()
