from math import inf

from my_tools import *


def main():
    lines = get_lines('input.txt')
    numbers = list(map(int, lines[0]))

    height = 6
    width = 25
    layer_size = height * width
    layers_count = len(numbers) // layer_size

    min_0 = inf
    value = 0
    for i in range(layers_count):
        layer = numbers[i * layer_size:(i + 1) * layer_size]
        count_0 = layer.count(0)
        if count_0 < min_0:
            min_0 = count_0
            value = layer.count(1) * layer.count(2)

    print(value)


if __name__ == '__main__':
    print()
    main()
