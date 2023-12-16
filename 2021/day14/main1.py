from collections import namedtuple

CoordsBase = namedtuple('CoordsBase', ['y', 'x'])


class Coords(CoordsBase):
    def __add__(self, other):
        return Coords(self.y + other.end_y, self.x + other.end_x)


def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    steps = 10

    word = lines[0]
    instructions = lines[2:]

    insertions = dict()
    for instruction in instructions:
        i = instruction.split(' -> ')
        insertions[i[0]] = i[1]

    for _ in range(steps):
        new_word = word[0]
        for i in range(len(word) - 1):
            pair = word[i] + word[i+1]
            if pair in insertions:
                new_word += insertions[pair]
            new_word += word[i+1]
        word = new_word


    letter_count = dict()
    for letter in word:
        letter_count[letter] = 0
    for letter in word:
        letter_count[letter] += 1

    low = min(letter_count.values())
    high = max(letter_count.values())
    print(letter_count)
    print(low, high)
    print()
    print(high - low)


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


if __name__ == '__main__':
    print()
    main()
