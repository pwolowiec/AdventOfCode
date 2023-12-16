from collections import namedtuple

CoordsBase = namedtuple('CoordsBase', ['y', 'x'])


class Coords(CoordsBase):
    def __add__(self, other):
        return Coords(self.y + other.end_y, self.x + other.end_x)


def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    steps = 40

    word = lines[0]
    first_character = word[0]
    last_character = word[-1]

    instructions = lines[2:]
    insertions = dict()
    for instruction in instructions:
        i = instruction.split(' -> ')
        insertions[i[0]] = i[1]

    character_pairs = dict()
    for i in range(len(word) - 1):
        pair = word[i:i + 2]
        if pair not in character_pairs:
            character_pairs[pair] = 0
        character_pairs[pair] += 1

    for p in character_pairs:
        print(p, character_pairs[p])
    print()

    for _ in range(steps):
        new_pairs = dict()
        for pair in character_pairs:
            if pair in insertions:
                new_pair_1 = pair[0] + insertions[pair]
                new_pair_2 = insertions[pair] + pair[1]
                for new_pair in [new_pair_1, new_pair_2]:
                    if new_pair not in new_pairs:
                        new_pairs[new_pair] = 0
                    new_pairs[new_pair] += character_pairs[pair]
        character_pairs = new_pairs

        for p in character_pairs:
            print(p, character_pairs[p])
        print()

    letter_count = dict()
    for pair in character_pairs:
        letter_count[pair[0]] = 0
        letter_count[pair[1]] = 0
    for pair in character_pairs:
        letter_count[pair[0]] += character_pairs[pair]
        letter_count[pair[1]] += character_pairs[pair]

    letter_count[first_character] += 1
    letter_count[last_character] += 1

    for letter in letter_count:
        letter_count[letter] //= 2

    for letter in letter_count:
        print(letter, letter_count[letter])
    print()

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
