from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    n = int(lines[0])
    print(n)
    print(part1(n // 10))


def pentagonal_number(n):
    return ((3 * n - 1) * n) // 2


# for input 0, 1, 2, 3, 4, 5, 6 return 0, 1, -1, 2, -2, 3, -3
def number_away_from_0(n):
    magnitude = (n + 1) // 2
    sgn = 2 * (n % 2) - 1
    return sgn * magnitude


# for input 0, 1, 2, 3, 4, 5, 6 return 0, 1, 1, -1, -1, 1, 1
def sign_for_number(n):
    if n == 0:
        return 0
    magnitude = (n + 1) // 2
    sgn = 2 * (magnitude % 2) - 1
    return sgn


def part1(goal):
    sigma = [0]
    for n in integers_from(1):
        s = 0
        for i in integers_from(1):
            number_away = number_away_from_0(i)
            pent = pentagonal_number(number_away)
            x = n - pent
            sgn = sign_for_number(i)

            if x < 0:
                break
            if x == 0:
                value = sgn * n
            else:
                value = sgn * sigma[x]
            s += value
        sigma.append(s)
        print(n, s)
        if s >= goal:
            return n


if __name__ == '__main__':
    print()
    main()
