from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    print(solve(lines, True))
    print(solve(lines, False))


def solve(lines, is_part1):
    counts = [dict() for _ in range(len(lines[0]))]
    for line in lines:
        for i, c in enumerate(line):
            if c not in counts[i]:
                counts[i][c] = 0
            counts[i][c] += 1
    answer = ''
    for c in counts:
        c = sorted(c.items(), key=lambda x: x[1], reverse=is_part1)
        answer += c[0][0]
    return answer


if __name__ == '__main__':
    print()
    main()
