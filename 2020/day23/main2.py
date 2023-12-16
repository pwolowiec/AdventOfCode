from my_tools import *


class Link:
    def __init__(self, value):
        self.value: int = value
        self.selected: bool = False
        self.lower = None
        self.next = None


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    max_number = 1000000
    moves = 10000000

    numbers = list(map(int, lines[0])) + list(range(10, max_number + 1))

    links = [Link(n) for n in numbers]

    for i in range(max_number - 1):
        links[i].next = links[i + 1]
    links[max_number - 1].next = links[0]

    for i in range(10):
        value = links[i].value - 1
        if value == 0:
            value = max_number
        links[i].lower = links[numbers.index(value)]
    for i in range(10, max_number):
        links[i].lower = links[i - 1]

    current = links[0]
    for i in range(moves):
        # print(f'{i:07}')

        selected1 = current.next
        selected2 = selected1.next
        selected3 = selected2.next
        all_selected = [selected1, selected2, selected3]

        for s in all_selected:
            s.selected = True

        lower = current.lower
        while lower.selected:
            lower = lower.lower

        current.next = selected3.next
        selected3.next = lower.next
        lower.next = selected1

        for s in all_selected:
            s.selected = False

        current = current.next

    a = links[0].next
    b = a.next

    print()
    print(a.value, b.value)
    print(a.value * b.value)


if __name__ == '__main__':
    print()
    main()
