from math import inf

from my_tools import *


def main():
    lines = get_lines('input.txt')
    numbers = list(map(int, lines[0]))

    height = 6
    width = 25
    layer_size = height * width
    layers_count = len(numbers) // layer_size

    image = [2 for _ in range(layer_size)]

    for i in range(layers_count):
        layer = numbers[i * layer_size:(i + 1) * layer_size]
        for j in range(layer_size):
            if image[j] == 2:
                image[j] = layer[j]

    for y in range(height):
        s = ''
        for x in range(width):
            if image[y * width + x] == 0:
                s += '  '
            else:
                s += '##'
        print(s)
    print()


if __name__ == '__main__':
    print()
    main()
