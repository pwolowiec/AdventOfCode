import math
from collections import namedtuple
from copy import copy

CoordsBase = namedtuple('CoordsBase', ['y', 'x'])
TimedCoordsBase = namedtuple('TimedCoordsBase', ['coords', 't', 'stage'])


class Coords(CoordsBase):
    def __add__(self, other):
        return Coords(self.y + other.end_y, self.x + other.end_x)

    def __mod__(self, other):
        if type(other) == Coords:
            return Coords(self.y % other.end_y, self.x % other.end_x)
        return None


class TimedCoords(TimedCoordsBase):
    def __add__(self, other):
        return TimedCoords(self.coords + other.coords, self.t + other.t, self.stage + other.stage)


def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    # for line in lines:
    #     print(line)
    # print()

    lines = lines[1:-1]
    for i in range(len(lines)):
        lines[i] = lines[i][1:-1]

    height = len(lines)
    width = len(lines[0])
    no_of_states = math.lcm(height, width)

    neighbors = [Coords(0, 0),
                 Coords(-1, 0),
                 Coords(0, 1),
                 Coords(1, 0),
                 Coords(0, -1)]
    start_coords = Coords(0, 1)
    end_coords = Coords(height + 1, width)

    walls = set()
    for y in range(height + 2):
        walls.add(Coords(y, 0))
        walls.add(Coords(y, width + 1))
    for x in range(width + 2):
        walls.add(Coords(0, x))
        walls.add(Coords(height + 1, x))
    walls.remove(start_coords)
    walls.remove(end_coords)
    walls.add(Coords(-1, 1))
    walls.add(Coords(height + 2, width))

    blizzards = []
    for y in range(height):
        for x in range(width):
            coords = Coords(y, x)
            if lines[y][x] == '^':
                blizzards.append((coords, 1))
            elif lines[y][x] == '>':
                blizzards.append((coords, 2))
            elif lines[y][x] == 'v':
                blizzards.append((coords, 3))
            elif lines[y][x] == '<':
                blizzards.append((coords, 4))

    blizzard_to_obstacle = Coords(1, 1)
    size = Coords(height, width)
    state_obstacles = []
    for i in range(no_of_states):
        obstacles = copy(walls)
        for blizzard_coords in blizzards:
            obstacles.add(blizzard_coords[0] + blizzard_to_obstacle)
        state_obstacles.append(obstacles)

        # print(i)
        # for y in range(height + 2):
        #     line = ''
        #     for x in range(width + 2):
        #         coords = Coords(y, x)
        #         if coords in obstacles:
        #             line += '#'
        #         else:
        #             line += '.'
        #     print(line)
        # print()

        new_blizzards = []
        for (blizzard_coords, direction) in blizzards:
            new_blizzard_coords = (blizzard_coords + neighbors[direction]) % size
            new_blizzards.append((new_blizzard_coords, direction))
        blizzards = new_blizzards

    initial_state = TimedCoords(start_coords, 0, 0)
    visited_states = {initial_state}

    stage_goals = [end_coords, start_coords, end_coords]

    queue = [initial_state]
    while True:
        state = queue.pop(0)
        stage = state.stage
        stage_modifier = 0
        stage_goal = stage_goals[stage]
        if state.coords == stage_goal:
            stage_modifier = 1
        if stage + stage_modifier == 3:
            print(state.t - 1)
            break
        for neighbor in neighbors:
            new_state = state + TimedCoords(neighbor, 1, stage_modifier)
            if new_state not in visited_states:
                visited_states.add(new_state)
                if new_state.coords not in state_obstacles[state.t % no_of_states]:
                    queue.append(new_state)

    print()


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
