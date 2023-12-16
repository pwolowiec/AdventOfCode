def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


def main():
    lines = get_input('example.txt')
    # lines = get_input('input.txt')

    (x, y) = (0, 0)
    (xt, yt) = (0, 0)

    visited = set()
    visited.add((xt, yt))

    for line in lines:
        if line[0] == 'R':
            (xd, yd) = (1, 0)
        elif line[0] == 'L':
            (xd, yd) = (-1, 0)
        elif line[0] == 'U':
            (xd, yd) = (0, 1)
        else:
            (xd, yd) = (0, -1)
        count = int(line[2:])

        for i in range(count):
            x += xd
            y += yd

            if xt == x-2:
                xt = x-1
                yt = y
            if xt == x+2:
                xt = x+1
                yt = y
            if yt == y-2:
                yt = y-1
                xt = x
            if yt == y + 2:
                yt = y + 1
                xt = x

            visited.add((xt, yt))

    print(len(visited))


if __name__ == '__main__':
    main()
