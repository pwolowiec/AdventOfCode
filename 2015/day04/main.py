from my_tools import *
import hashlib
from itertools import count


def process1(line):
    for i in count(1):
        name = line + str(i)
        h = hashlib.md5(name.encode()).hexdigest()
        if h.startswith('00000'):
            return i


def process2(line):
    for i in count(1):
        name = line + str(i)
        h = hashlib.md5(name.encode()).hexdigest()
        if h.startswith('000000'):
            return i


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    for line in lines:
        print(process1(line))
        print(process2(line))
        print()


if __name__ == '__main__':
    print()
    main()
