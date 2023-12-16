from intcode17 import Intcode


def main():
    intcode = Intcode('input.txt')

    runner = intcode.run()
    data = next(runner)
    print(''.join(list(map(chr, data))))


if __name__ == '__main__':
    print()
    main()
