from my_tools import *


def main():
    # blocks = get_blocks_of_lines('example.txt')
    blocks = get_blocks_of_lines('input.txt')

    # characters = extract_characters(blocks[0], blocks[1][0])
    formulas = extract_formulas(blocks[0])
    # text = extract_text(blocks[1][0])
    text = blocks[1][0]

    # print(f'part1: {part1(formulas, text)}')
    print(f'part2: {part2(formulas, text)}')


def extract_characters(formula_lines, text):
    s = set()

    for letter in extract_text(text):
        s.add(letter)

    all_formulas, _ = extract_formulas(formula_lines)

    for letter, formulas in all_formulas.items():
        s.add(letter)
        for formula in formulas:
            for l2 in extract_text(formula):
                s.add(l2)

    return s


def extract_formulas(lines):
    formulas = dict()

    for line in lines:
        a, b = line.split(' => ')
        if a not in formulas:
            formulas[a] = list()
        formulas[a].append(b)
        for cb in b:
            if cb not in formulas:
                formulas[cb] = list()

    return formulas


def extract_text(line):
    processed_line = ''
    for c in line:
        if c.isupper():
            processed_line += ','
        processed_line += c
    processed_line = processed_line[1:]
    return processed_line.split(',')


def part1(formulas, text):
    answers = set()
    for i, c in enumerate(text):
        if c in formulas:
            for f in formulas[c]:
                answer = ''.join(text[:i]) + f + ''.join(text[i + 1:])
                answers.add(answer)
    return len(answers)


def part2(formulas, answer):
    g_index = answer.index('G')
    print(answer[:g_index+1])



    texts = {('e', 0)}
    for no_of_steps in integers_from(1):
        new_texts = set()
        total_len = 0
        for text, index in texts:
            total_len += len(text)
    #         for i in range(index, len(text)):
    #             for formula in formulas[text[i]]:
    #                 new_text = text[:i] + formula + text[i + 1:]
    #                 if new_text == answer:
    #                     return no_of_steps
    #                 if new_text not in all_texts:
    #                     all_texts.add(new_text)
    #                     if len(new_text) < len(answer):
    #                         new_texts.add((new_text, i))
    #
    #             if text[i] != answer[i]:
    #                 break
    #     print(len(texts), total_len // len(texts))
    #
    #     texts = new_texts


if __name__ == '__main__':
    print()
    main()
