def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


def get_score(y, x, trees):
    h = len(trees)
    w = len(trees[0])

    height = trees[y][x]

    l, r, t, b = 0, 0, 0, 0
    for j in reversed(range(x)):  # score to the left
        l += 1
        if trees[y][j] >= height:
            break
    for j in range(x + 1, w):  # score to the right
        r += 1
        if trees[y][j] >= height:
            break
    for i in reversed(range(y)):  # score to the top
        t += 1
        if trees[i][x] >= height:
            break
    for i in range(y + 1, h):  # score to the bottom
        b += 1
        if trees[i][x] >= height:
            break
    # print(x, y, ' ', l, r, t, b, ' ', l * r * t * b)
    return l * r * t * b


def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    # for line in lines:
    #     print(line)

    trees = [[int(t) for t in line] for line in lines]

    h = len(trees)
    w = len(trees[0])

    max_score = 0
    for i in range(h):
        for j in range(w):
            score = get_score(i, j, trees)
            if max_score < score:
                max_score = score
    print(max_score)


if __name__ == '__main__':
    main()
