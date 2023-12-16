from itertools import permutations

from intcode7 import Intcode
from my_tools import *


def main():
    max_signal = 0
    for permutation in permutations(range(5, 10)):
        intcodes = []
        runners = []
        for i in permutation:
            intcode = Intcode('input.txt')
            intcode.input_values([i])
            runner = intcode.run()
            next(runner)
            intcodes.append(intcode)
            runners.append(runner)

        signal = 0
        is_done = False
        while not is_done:
            for i in range(5):
                intcodes[i].input_values([signal])
                data, is_done = next(runners[i])
                signal = data[0]

        max_signal = max(max_signal, signal)
    print(max_signal)


if __name__ == '__main__':
    print()
    main()
