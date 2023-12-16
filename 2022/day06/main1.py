
def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    line = lines[0]
    # size = 4  # part 1
    size = 14  # part 2
    for i in range(size, len(line)):
        if len(set(line[i - size:i])) == size:
            print(i)
            break


if __name__ == '__main__':
    main()
