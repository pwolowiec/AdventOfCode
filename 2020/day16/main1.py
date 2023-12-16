from my_tools import *


def split_range(r: str):
    return list(map(int, r[r.find(':') + 2:].replace(' or ', '-').split('-')))


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    ranges, my_ticket, other_tickets = '\n'.join(lines).split('\n\n')
    ranges = list(map(split_range, ranges.split('\n')))
    my_ticket = list(map(int, my_ticket.split('\n')[1].split(',')))
    other_tickets = list(map(lambda ticket: list(map(int, ticket.split(','))), other_tickets.split('\n')[1:]))

    # for r in ranges:
    #     print(r)
    # print()
    # print(my_ticket)
    # print()
    # for t in other_tickets:
    #     print(t)
    #
    # print()

    acceptable = set()
    for r in ranges:
        for v in range(r[0], r[1] + 1):
            acceptable.add(v)
        for v in range(r[2], r[3] + 1):
            acceptable.add(v)

    invalid = []
    for ticket in other_tickets:
        for v in ticket:
            if v not in acceptable:
                invalid.append(v)

    print(sum(invalid))


if __name__ == '__main__':
    print()
    main()
