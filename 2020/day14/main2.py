from my_tools import *


def apply_mask_to_bit(mb):
    mask, b = mb
    if mask == '1':
        return '1'
    if mask == '0':
        return b
    return 'X'


def swap_indexes(addresses, i, j):
    for index, address in enumerate(addresses):
        s = list(address)
        s[i], s[j] = s[j], s[i]
        addresses[index] = ''.join(s)


class Node:
    def __init__(self):
        self.children = None
        self.value = 0

    def set_value(self, address, value):
        if address == '':
            self.value = value
            return

        this_bit, rest = address[0], address[1:]
        if self.children is None:
            self.children = [Node(), Node()]

        if this_bit == 'X':
            self.children[0].set_value(rest, value)
            self.children[1].set_value(rest, value)
        else:
            self.children[int(this_bit)].set_value(rest, value)

    def get_total_value(self):
        total = self.value
        if self.children is not None:
            total += self.children[0].get_total_value()
            total += self.children[1].get_total_value()
        return total


def main():
    # lines = get_input('example2.txt')
    lines = get_lines('input.txt')

    addresses = []
    values = []

    mask = ''
    for line in lines:
        if line.startswith('mask'):
            mask = line[7:]
        else:
            index, value = map(int, line[4:].split('] = '))
            b = '{0:036b}'.format(index)
            b = ''.join(map(apply_mask_to_bit, zip(mask, b)))
            addresses.append(b)
            values.append(value)

    root = Node()
    for address, value in zip(addresses, values):
        root.set_value(address, value)

    print(root.get_total_value())

    # for i in range(35, -1, -1):
    #     last = addresses[-1]
    #     if last[i] == 'X':
    #         continue
    #     for j, x in enumerate(last[:i]):
    #         if x == 'X':
    #             swap_indexes(addresses, i, j)
    #             break
    #     else:
    #         break

    # count = []
    # for i in range(36):
    #     count.append(list(map(lambda x: x[0][i], entries)).count('X'))
    # count.sort()
    # print(count)


if __name__ == '__main__':
    print()
    main()
