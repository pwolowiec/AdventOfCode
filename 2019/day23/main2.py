from intcode23 import Intcode
from my_tools import *


def main():
    intcodes = []
    runners = []

    nat_history = set()
    nat = None

    for i in range(50):
        intcode = Intcode('input.txt')
        intcode.input_values([i])
        runners.append(intcode.run())
        next(runners[i])
        next(runners[i])
        intcodes.append(intcode)

    queues = [[] for _ in range(50)]
    for _ in range(1000):
        is_idle = True
        for i in range(50):
            if len(queues[i]) == 0:
                intcodes[i].input_values([-1])
            else:
                is_idle = False
                x, y = queues[i].pop(0)
                intcodes[i].input_values([x, y])
                next(runners[i])
            data = next(runners[i])
            if len(data) > 0:
                is_idle = False

            print(f'{i:2} {data}')

            while len(data) > 0:
                destination, x, y, data = data[0], data[1], data[2], data[3:]
                if destination == 255:
                    nat = (x, y)
                else:
                    queues[destination].append((x, y))

        if is_idle:
            if nat in nat_history:
                print(nat[1])
                return
            nat_history.add(nat)
            queues[0].append(nat)

        # print()
        # for i in range(50):
        #     print(f'Q[{i:2}] {queues[i]}')
        # print()
        print()


if __name__ == '__main__':
    print()
    main()
