from intcode21 import Intcode


def main():
    intcode = Intcode('input.txt')

    instructions = """
OR A J
AND B J
AND C J
NOT J T
OR H J
OR E J
AND D J
AND T J
RUN
"""[1:]

    ascii_instructions = list(map(ord, instructions))

    runner = intcode.run()
    intcode.input_values(ascii_instructions)
    data = next(runner)
    if data[-1] > 1000:
        print(data[-1])
    else:
        print(''.join(list(map(chr, data))))


if __name__ == '__main__':
    print()
    main()
