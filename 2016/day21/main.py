from my_tools import *
import itertools


def main():
    # lines, text = get_lines('example.txt'), 'abcde'
    lines, text = get_lines('input.txt'), 'abcdefgh'

    print(scramble(lines, text))
    print(part2(lines, 'fbgdceah'))


def part2(lines, scrambled):
    for word in list(itertools.permutations(scrambled)):
        word = ''.join(word)
        if scramble(lines, word) == scrambled:
            return word


def scramble(lines, text):
    for line in lines:
        numbers = extract_numbers(line)
        if line.startswith('swap position'):
            x, y = min(numbers), max(numbers)
            text = text[:x] + text[y] + text[x + 1:y] + text[x] + text[y + 1:]
        elif line.startswith('swap letter'):
            x, y = line[len('swap letter ')], line[-1]
            text = text.replace(x, '#').replace(y, x).replace('#', y)
        elif line.startswith('rotate left'):
            x = numbers[0] % len(text)
            text = text[x:] + text[:x]
        elif line.startswith('rotate right'):
            x = numbers[0] % len(text)
            text = text[-x:] + text[:-x]
        elif line.startswith('rotate based'):
            x = text.index(line[-1])
            if x >= 4:
                x += 1
            x += 1
            x %= len(text)
            text = text[-x:] + text[:-x]
        elif line.startswith('reverse'):
            x, y = min(numbers), max(numbers)
            text = text[:x] + ''.join(reversed(text[x:y + 1])) + text[y + 1:]
        elif line.startswith('move'):
            x, y = numbers
            text, letter = text[:x] + text[x + 1:], text[x]
            text = text[:y] + letter + text[y:]
    return text


if __name__ == '__main__':
    print()
    main()
