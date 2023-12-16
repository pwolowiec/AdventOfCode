from math import lcm

from my_tools import *


def main():
    # lines = get_lines('example.txt')
    # lines = get_lines('example2.txt')
    lines = get_lines('input.txt')

    positions = []
    velocities = []
    for line in lines:
        line = line[3:-1].replace(' y=', '').replace(' z=', '')
        positions.append(list(map(int, line.split(','))))
        velocities.append([0, 0, 0])

    step_counts = []

    for coordinate_index in range(3):
        pos = [position[coordinate_index] for position in positions]
        vel = [velocity[coordinate_index] for velocity in velocities]

        init_situation = (tuple(pos), tuple(vel))

        step_count = 0
        while True:
            step_count += 1
            for index, moon1 in enumerate(pos):
                for moon2 in pos:
                    vel[index] += sign(moon2 - moon1)
            for index, velocity in enumerate(vel):
                pos[index] += velocity

            situation = (tuple(pos), tuple(vel))
            if situation == init_situation:
                step_counts.append(step_count)
                break

    print(lcm(*step_counts))


if __name__ == '__main__':
    print()
    main()
