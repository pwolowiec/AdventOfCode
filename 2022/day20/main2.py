def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    numbers = [int(line) * 811589153 for line in lines]
    size = len(numbers)
    order = [i for i in range(size)]
    zero_index = [i for i in range(size) if numbers[i] == 0][0]

    # print(numbers)

    for z in range(10):
        for i in range(size):
            number = numbers[i]
            old_order = order[i]
            new_order = (old_order + number) % (size - 1)
            if new_order == 0:
                new_order = size - 1

            for j in range(size):
                if old_order < order[j] <= new_order:
                    order[j] -= 1
                elif new_order <= order[j] < old_order:
                    order[j] += 1

            order[i] = new_order

    anti_order = [0] * size
    for a in range(size):
        anti_order[order[a]] = a

    x1 = numbers[anti_order[(order[zero_index] + 1000) % size]]
    x2 = numbers[anti_order[(order[zero_index] + 2000) % size]]
    x3 = numbers[anti_order[(order[zero_index] + 3000) % size]]

    print(x1, x2, x3)
    print(x1 + x2 + x3)


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
