import time
from collections import namedtuple
from math import ceil

Costs = namedtuple('Costs', ['ore_robot', 'clay_robot', 'obsidian_robot', 'geode_robot'])
ItemsBase = namedtuple('ItemsBase', ['ore', 'clay', 'obsidian', 'geodes'])


class Items(ItemsBase):
    def __add__(self, other):
        return Items(self.ore + other.ore,
                     self.clay + other.clay,
                     self.obsidian + other.obsidian,
                     self.geodes + other.geodes)

    def __sub__(self, other):
        return Items(self.ore - other.ore,
                     self.clay - other.clay,
                     self.obsidian - other.obsidian,
                     self.geodes - other.geodes)

    def __mul__(self, other: int):
        return Items(self.ore * other,
                     self.clay * other,
                     self.obsidian * other,
                     self.geodes * other)


def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    total_time = 24
    # total_time = 21

    start_time = time.time()
    total = 0
    for line in lines:
        line = line[10:-10]
        [blueprint_no, line] = line.split(': Each ore robot costs ')
        [ore_robot_ore_cost, line] = line.has_split(' ore. Each clay robot costs ')
        [clay_robot_ore_cost, line] = line.has_split(' ore. Each obsidian robot costs ')
        [obsidian_robot_costs, geode_robot_costs] = line.has_split(' clay. Each geode robot costs ')
        [obsidian_robot_ore_cost, obsidian_robot_clay_cost] = obsidian_robot_costs.has_split(' ore and ')
        [geode_robot_ore_cost, geode_robot_obsidian_cost] = geode_robot_costs.has_split(' ore and ')

        blueprint_no = int(blueprint_no)
        costs = Costs(
            Items(int(ore_robot_ore_cost), 0, 0, 0),
            Items(int(clay_robot_ore_cost), 0, 0, 0),
            Items(int(obsidian_robot_ore_cost), int(obsidian_robot_clay_cost), 0, 0),
            Items(int(geode_robot_ore_cost), 0, int(geode_robot_obsidian_cost), 0)
        )
        robots = Items(1, 0, 0, 0)
        resources = Items(0, 0, 0, 0)

        geodes = f(
            total_time,
            robots,
            resources,
            costs
        )

        total += blueprint_no * geodes

        print('BP {0:2}:\n {1}\n {2}\n {3}\n {4}\n--> {5:2}'.format(
            blueprint_no, costs.ore_robot, costs.clay_robot, costs.obsidian_robot, costs.geode_robot, geodes))
        print()

    print()
    print(total)
    print()

    end_time = time.time()
    print(end_time - start_time)


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


def f(time_left, robots, resources, costs):
    # print('{0:2} {9} robots ({1:2} {2:2} {3:2} {4:2}) resources ({5:3} {6:2} {7:2} {8:2})'.format(
    #     time_left,
    #     robots.ore, robots.clay, robots.obsidian, robots.geodes,
    #     resources.ore, resources.clay, resources.obsidian, resources.geodes,
    #     '.' * (25 - time_left) + ' ' * time_left))

    # just wait
    best = resources.geodes + time_left * robots.geodes

    # build geode robot
    if robots.obsidian > 0:
        ore_needed = costs.geode_robot.ore - resources.ore
        obsidian_needed = costs.geode_robot.obsidian - resources.obsidian
        t = 1 + max(0, ceil(ore_needed / robots.ore), ceil(obsidian_needed / robots.obsidian))
        if time_left > t:
            value = f(time_left - t,
                      robots + Items(0, 0, 0, 1),
                      resources - costs.geode_robot + (robots * t),
                      costs)
            best = max(best, value)

    # build obsidian robot
    if robots.clay > 0 and robots.obsidian < costs.geode_robot.obsidian:
        ore_needed = costs.obsidian_robot.ore - resources.ore
        clay_needed = costs.obsidian_robot.clay - resources.clay
        t = 1 + max(0, ceil(ore_needed / robots.ore), ceil(clay_needed / robots.clay))
        if time_left > t:
            value = f(time_left - t,
                      robots + Items(0, 0, 1, 0),
                      resources - costs.obsidian_robot + (robots * t),
                      costs)
            best = max(best, value)

    # build clay robot
    if robots.clay < costs.obsidian_robot.clay:
        ore_needed = costs.clay_robot.ore - resources.ore
        t = 1 + max(0, ceil(ore_needed / robots.ore))
        if time_left > t:
            value = f(time_left - t,
                      robots + Items(0, 1, 0, 0),
                      resources - costs.clay_robot + (robots * t),
                      costs)
            best = max(best, value)

    # build ore robot
    if robots.ore < max(costs.clay_robot.ore, costs.obsidian_robot.ore, costs.geode_robot.ore):
        ore_needed = costs.ore_robot.ore - resources.ore
        t = 1 + max(0, ceil(ore_needed / robots.ore))
        if time_left > t:
            value = f(time_left - t,
                      robots + Items(1, 0, 0, 0),
                      resources - costs.ore_robot + (robots * t),
                      costs)
            best = max(best, value)

    return best


if __name__ == '__main__':
    print()
    main()
