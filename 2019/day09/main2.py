from intcode9 import Intcode


def main():
    Intcode('example0.txt').test(5, [12410607])
    Intcode('example1.txt').test(1, [109, 1, 204, -1, 1001, 100, 1, 100, 1008, 100, 16, 101, 1006, 101, 0, 99])
    Intcode('example2.txt').test(1, [1219070632396864])
    Intcode('example3.txt').test(1, [1125899906842624])
    Intcode('input9.txt').test(1, [3546494377])
    Intcode('input9.txt').test(2, [47253])


if __name__ == '__main__':
    print()
    main()
