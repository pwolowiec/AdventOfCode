from intcode21 import Intcode


def main():
    intcode = Intcode('input.txt')

    instructions = """
NOT A J
NOT B T
OR T J
NOT C T
OR T J
AND D J
WALK
"""[1:]

    print(instructions)
    ascii_instructions = list(map(ord, instructions))

    runner = intcode.run()
    intcode.input_values(ascii_instructions)
    data = next(runner)
    print(data)
    print(''.join(list(map(chr, data))))


if __name__ == '__main__':
    print()
    main()
