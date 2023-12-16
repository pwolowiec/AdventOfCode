from my_tools import *


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    mask = ''
    mem = dict()

    for line in lines:
        if line.startswith('mask'):
            mask = line[7:]
        else:
            index, value = map(int, line[4:].split('] = '))
            b = '{0:036b}'.format(value)
            b = ''.join(map(lambda x: x[1] if x[0] == 'X' else x[0], zip(mask, b)))
            mem[index] = int(b, 2)

    print(sum(mem.values()))


if __name__ == '__main__':
    print()
    main()
