def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    trees = [[int(t) for t in line] for line in lines]

    h = len(trees)
    w = len(trees[0])

    visible = set()
    for i in range(h):  # visible from left
        height = -1
        for j in range(w):
            if trees[i][j] > height:
                height = trees[i][j]
                visible.add((i, j))
                if height == 9:
                    break
    for i in range(h):  # visible from right
        height = -1
        for j in reversed(range(w)):
            if trees[i][j] > height:
                height = trees[i][j]
                visible.add((i, j))
                if height == 9:
                    break

    for j in range(w):  # visible from top
        height = -1
        for i in range(h):
            if trees[i][j] > height:
                height = trees[i][j]
                visible.add((i, j))
                if height == 9:
                    break
    for j in range(w):  # visible from top
        height = -1
        for i in reversed(range(h)):
            if trees[i][j] > height:
                height = trees[i][j]
                visible.add((i, j))
                if height == 9:
                    break

    print(len(visible))


if __name__ == '__main__':
    main()
