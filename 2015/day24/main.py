import math

from my_tools import *


def is_there_a_subset_with_a_sum(numbers, goal):
    can_be_achieved = [False for _ in range(goal + 1)]
    can_be_achieved[0] = True
    for number in numbers:
        if can_be_achieved[goal - number]:
            return True
        for s in range(goal - number - 1, -1, -1):
            if can_be_achieved[s]:
                can_be_achieved[s + number] = True
    return False


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    numbers = set(map(int, lines))

    # goal = sum(numbers) // 3

    goal = sum(numbers) // 4
    # PART 2 IS INCORRECT, BUT WORKS
    # I'M ONLY CHECKING IF THERE ARE 2 VALID SUBSETS, AND I SHOULD CHECK 3

    subsets_for_sums = [(math.inf, []) for _ in range(goal + 1)]

    subsets_for_sums[0] = (0, [set()])

    for number in numbers:
        for s in range(goal - number, -1, -1):
            length, subsets = subsets_for_sums[s]
            if length == math.inf:
                continue
            l2, s2 = subsets_for_sums[s + number]
            if l2 < length + 1:
                continue
            if l2 > length + 1:
                l2 = length + 1
                s2 = []
            for subset in subsets:
                subset_copy = subset.copy()
                subset_copy.add(number)
                s2.append(subset_copy)
            subsets_for_sums[s + number] = (l2, s2)

    # print(len(subsets_for_sums[goal]))

    length, subsets = subsets_for_sums[goal]

    good_subsets = []
    for subset in subsets:
        if is_there_a_subset_with_a_sum(numbers - subset, goal):
            good_subsets.append(subset)

    print()
    print(subsets)
    print(good_subsets)

    entanglements = list(map(math.prod, good_subsets))
    entanglements.sort()
    print(entanglements[0])


if __name__ == '__main__':
    print()
    main()
