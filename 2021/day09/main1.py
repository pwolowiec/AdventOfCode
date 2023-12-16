def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    for line in lines:
        print(line)
    print()

    height = len(lines)
    width = len(lines[0])

    points = [[9] * (width + 2)]
    for line in lines:
        row = [9]
        for elem in line:
            row.append(int(elem))
        row.append(9)
        points.append(row)
    points.append([9] * (width + 2))

    for row in points:
        print(row)
    print()

    value = 0
    for y in range(1, height + 1):
        for x in range(1, width + 1):
            if points[y][x] < points[y - 1][x] \
                    and points[y][x] < points[y + 1][x] \
                    and points[y][x] < points[y][x - 1] \
                    and points[y][x] < points[y][x + 1]:
                value += 1 + points[y][x]
    print(value)


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
