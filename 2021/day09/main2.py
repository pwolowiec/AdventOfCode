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
            x = int(elem)
            if x == 9:
                row.append(9)
            else:
                row.append(0)
        row.append(9)
        points.append(row)
    points.append([9] * (width + 2))

    for row in points:
        print(row)
    print()

    neighbors = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    counts = []

    for y in range(1, height + 1):
        for x in range(1, width + 1):
            if points[y][x] != 9:
                count = 0
                points[y][x] = 9
                queue = [(y, x)]
                while len(queue) > 0:
                    count += 1
                    (yy, xx) = queue.pop(0)
                    for n in neighbors:
                        yyy = yy + n[0]
                        xxx = xx + n[1]
                        if points[yyy][xxx] != 9:
                            points[yyy][xxx] = 9
                            queue.append((yyy, xxx))
                counts.append(count)

    counts.sort()
    print(counts)
    print(counts[-1] * counts[-2] * counts[-3])


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
