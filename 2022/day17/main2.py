from collections import namedtuple

Coords = namedtuple('Coords', ['y', 'x'])


def main():
    # no_of_rocks = 1180 + 1740 * 2
    no_of_rocks = 1000000000000

    # 1180 -> 1878
    # 1180 + 1740 * 1 -> 4637 = 1878 + 2759
    # 1180 + 1740 * 2 -> 7396 = 1878 + 2759 * 2

    x = (no_of_rocks - 1180) // 1740
    print(1878+x*2759)


if __name__ == '__main__':
    print()
    main()
