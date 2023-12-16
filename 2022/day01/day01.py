# day 3

def get_input(filename):
    file = open(filename, 'r')
    return file.readlines()


if __name__ == '__main__':
    lines = get_input('input1.txt')
    lines.append("")

    sums = []
    value = 0
    for line in lines:
        line = line.strip()
        if line == "":
            sums.append(value)
            value = 0
        else:
            value += int(line)

    sums.sort()
    print(sums[-1]+sums[-2]+sums[-3])
