from my_tools import *


def is_ok(number):
    s = str(number)
    if s[0] == s[1] or s[1] == s[2] or s[2] == s[3] or s[3] == s[4] or s[4] == s[5]:
        if s[0] <= s[1] <= s[2] <= s[3] <= s[4] <= s[5]:
            return True
    return False


def main():
    lines = get_lines('input.txt')

    a, b = lines[0].split('-')
    a, b = int(a), int(b)

    count = 0
    for i in range(a, b + 1):
        if is_ok(i):
            count += 1

    print(count)


if __name__ == '__main__':
    print()
    main()
