from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    no_of_steps = 1000

    positions = []
    velocities = []

    for line in lines:
        line = line[3:-1].replace(' y=', '').replace(' z=', '')
        x, y, z = list(map(int, line.split(',')))

        positions.append(Coords3(x, y, z))
        velocities.append(Coords3(0, 0, 0))

    for _ in range(no_of_steps):
        for index, moon1 in enumerate(positions):
            for moon2 in positions:
                velocities[index] += (moon2 - moon1).sign()
        for index, velocity in enumerate(velocities):
            positions[index] += velocity

        # for position, velocity in zip(positions, velocities):
        #     print(f'pos=<x={position.x:3}, y={position.y:3}, z={position.z:3}>, '
        #           f'vel=<x={velocity.x:3}, y={velocity.y:3}, z={velocity.z:3}>')
        # print()

    energies = []
    for position, velocity in zip(positions, velocities):
        pot = abs(position).coords_sum()
        kin = abs(velocity).coords_sum()
        energies.append(pot * kin)

    print(sum(energies))


if __name__ == '__main__':
    print()
    main()
