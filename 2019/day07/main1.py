from itertools import permutations

from intcode7 import Intcode
from my_tools import *


def main():
    max_signal = 0
    for permutation in permutations(range(5)):
        signal = 0
        for i in permutation:
            intcode = Intcode('input.txt')
            intcode.input_values([i, signal])
            runner = intcode.run()
            signal = next(runner)[0]

        max_signal = max(max_signal, signal)
    print(max_signal)


if __name__ == '__main__':
    print()
    main()
