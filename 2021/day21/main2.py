from copy import copy

from my_tools import *

victory_score = 21


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    position = [int(lines[0][-1]), int(lines[1][-1])]

    worlds0 = count_worlds(position[0])
    worlds1 = count_worlds(position[1])

    victory_worlds_for_player0 = 0
    for i in range(1, len(worlds0)):
        world = worlds0[i]
        v = world[0] * worlds1[i - 1][1]
        victory_worlds_for_player0 += v

    victory_worlds_for_player1 = 0
    for i in range(1, len(worlds1)):
        world = worlds1[i]
        v = world[0] * worlds0[i][1]
        victory_worlds_for_player1 += v

    print(victory_worlds_for_player0, victory_worlds_for_player1)
    print(max(victory_worlds_for_player0, victory_worlds_for_player1))


def count_worlds(position):
    die_roll_world_count = [0, 0, 0, 1, 3, 6, 7, 6, 3, 1]

    world = [0, 1]  # (victory, no_victory)
    worlds = [copy(world)]
    situations = [[0 for __ in range(11)] for _ in range(21)]
    situations[0][position] = 1

    # for i, s in enumerate(situations):
    #     print(i, ' ', *s)
    # print()

    while world[1] > 0:
        new_world = [0, 0]
        new_situations = [[0 for __ in range(11)] for _ in range(21)]
        for score, score_situations in enumerate(situations):
            for position, situation_count in enumerate(score_situations):
                for die_roll, world_count in enumerate(die_roll_world_count):
                    new_position = (position + die_roll - 1) % 10 + 1
                    new_score = score + new_position
                    new_situation_count = situation_count * world_count
                    if new_score > 20:
                        new_world[0] += new_situation_count
                    else:
                        new_world[1] += new_situation_count
                        new_situations[new_score][new_position] += new_situation_count
        situations = new_situations

        world = new_world
        worlds.append(copy(world))
    return worlds


if __name__ == '__main__':
    print()
    main()
