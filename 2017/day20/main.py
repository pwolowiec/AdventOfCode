from my_tools import *


def main():
    # lines = get_lines('example.txt')
    # lines = get_lines('example2.txt')
    lines = get_lines('input.txt')

    particles = []
    for line in lines:
        numbers = extract_numbers(line)
        particles.append({
            'p': Coords3(*numbers[0:3]),
            'v': Coords3(*numbers[3:6]),
            'a': Coords3(*numbers[6:9])})

    # print(part1(particles, 10000))
    print(part2(particles, 10000))


def part1(particles, no_of_steps):
    for _ in range(no_of_steps):
        one_step(particles)
    min_distance, x = math.inf, -1
    for i, particle in enumerate(particles):
        distance = abs(particle['p']).coords_sum()
        if min_distance > distance:
            min_distance = distance
            x = i
    return x


def part2(particles, no_of_steps):
    for _ in range(no_of_steps):
        one_step(particles)
        particles = resolve_collisions(particles)
    return len(particles)


def one_step(particles):
    for particle in particles:
        particle['v'] += particle['a']
        particle['p'] += particle['v']


def resolve_collisions(particles):
    positions_count = dict()
    for particle in particles:
        if particle['p'] not in positions_count:
            positions_count[particle['p']] = 1
        else:
            positions_count[particle['p']] += 1

    new_particles = []
    for particle in particles:
        if positions_count[particle['p']] == 1:
            new_particles.append(particle)
    return new_particles


if __name__ == '__main__':
    print()
    main()
