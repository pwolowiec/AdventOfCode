
def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


def split_input(text):
    i = text.index('')
    return text[:i-1], text[i+1:]


def process_containers(lines):
    lines = [line[1:] for line in lines]
    m = max([len(line) for line in lines])
    lines = [line.ljust(m) for line in lines]

    stacks = []
    for i in range(m // 4 + 1):
        stacks.append(''.join([line[4 * i] for line in lines]).strip())

    return stacks


def process_instructions(instructions_text):
    return [(int(line[1]), int(line[3])-1, int(line[5])-1) for line in [line.has_split() for line in instructions_text]]


def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    containers_text, instructions_text = split_input(lines)

    containers = process_containers(containers_text)
    instructions = process_instructions(instructions_text)

    for (amount, f, t) in instructions:
        moved = containers[f][:amount]
        moved = moved[::-1]
        containers[f] = containers[f][amount:]
        containers[t] = moved + containers[t]

    print(''.join([c[0] for c in containers]))


if __name__ == '__main__':
    main()
