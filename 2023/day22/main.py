from copy import copy

from my_tools import *


def fall_bricks(bricks, all_cubes):
    down = Coords3(0, 0, -1)

    falling_bricks = set()
    for i, brick in enumerate(bricks):
        while True:
            if any(cube.z == 1 for cube in brick):
                break
            if any(cube + down in all_cubes and
                   cube + down not in brick for cube in brick):
                break

            falling_bricks.add(i)
            new_brick = {cube + down for cube in brick}
            for cube in brick:
                all_cubes.pop(cube)
            for cube in new_brick:
                all_cubes[cube] = i
            brick = new_brick
            bricks[i] = brick
    return len(falling_bricks)


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    bricks = get_bricks(lines)
    all_cubes = get_all_cubes(bricks)
    fall_bricks(bricks, all_cubes)

    all_supports = get_supports(bricks, all_cubes)
    supported_by = get_supported_by(bricks, all_supports)

    print(part1(all_supports, supported_by))

    total = 0
    for i in range(len(bricks)):
        b = bricks[:i] + bricks[i + 1:]
        a = get_all_cubes(b)
        total += fall_bricks(b, a)
    print(total)


def part1(all_supports, supported_by):
    total = 0
    for supports in all_supports:
        if can_be_removed(supports, supported_by):
            total += 1
    return total


def can_be_removed(supports, supported_by):
    for s in supports:
        if len(supported_by[s]) == 1:
            return False
    return True


def get_supported_by(bricks, all_supports):
    supported_by = [set() for _ in range(len(bricks))]
    for i, supports in enumerate(all_supports):
        for support in supports:
            supported_by[support].add(i)
    return supported_by


def get_supports(bricks, all_cubes):
    up = Coords3(0, 0, 1)
    all_supports = []
    for i, brick in enumerate(bricks):
        supports = set()
        for cube in brick:
            if cube + up in all_cubes and cube + up not in brick:
                supports.add(all_cubes[cube + up])
        all_supports.append(supports)
    return all_supports


def get_all_cubes(bricks):
    all_cubes = dict()
    for i, brick in enumerate(bricks):
        for cube in brick:
            all_cubes[cube] = i
    return all_cubes


def get_bricks(lines):
    bricks = []
    for line in lines:
        cube1, cube2 = line.split('~')
        cube1 = Coords3.from_str(cube1)
        cube2 = Coords3.from_str(cube2)
        difference = Coords3.sign(cube2 - cube1)

        cube = cube1
        brick = {cube}
        while cube != cube2:
            cube += difference
            brick.add(cube)
        bricks.append(((min(cube1.z, cube2.z)), brick))
    bricks.sort()
    return [b[1] for b in bricks]


if __name__ == '__main__':
    print()
    main()
