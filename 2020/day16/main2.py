from my_tools import *


def split_range(r: str):
    name, rest = r.split(': ')
    return list(map(int, rest.replace(' or ', '-').split('-'))) + [name]


def are_values_in_range(values, ranges):
    for value in values:
        if not (ranges[0] <= value <= ranges[1] or ranges[2] <= value <= ranges[3]):
            return False
    return True


def get_valid_field_diagram(ranges, valid_tickets):
    no_of_fields = len(ranges)
    valid_field = []
    for index in range(no_of_fields):
        values = list(map(lambda x: x[index], valid_tickets))
        validity = ''
        for i in range(no_of_fields):
            if are_values_in_range(values, ranges[i]):
                validity += '1'
            else:
                validity += '.'
        valid_field.append(validity)
    return valid_field


def swap_values_in_ticket(ticket, index1, index2):
    ticket[index1], ticket[index2] = ticket[index2], ticket[index1]


def swap_values_in_all_tickets(my_ticket, valid_tickets, index1, index2):
    for ticket in valid_tickets:
        swap_values_in_ticket(ticket, index1, index2)
    swap_values_in_ticket(my_ticket, index1, index2)


def main():
    # lines = get_input('example2.txt')
    lines = get_lines('input.txt')

    ranges, my_ticket, other_tickets = '\n'.join(lines).split('\n\n')
    ranges = list(map(split_range, ranges.split('\n')))
    my_ticket = list(map(int, my_ticket.split('\n')[1].split(',')))
    other_tickets = list(map(lambda ticket: list(map(int, ticket.split(','))), other_tickets.split('\n')[1:]))

    acceptable = set()
    for r in ranges:
        for v in range(r[0], r[1] + 1):
            acceptable.add(v)
        for v in range(r[2], r[3] + 1):
            acceptable.add(v)

    valid_tickets = []
    for ticket in other_tickets:
        for v in ticket:
            if v not in acceptable:
                break
        else:
            valid_tickets.append(ticket)

    no_of_fields = len(ranges)
    for i in range(1, no_of_fields):
        valid_field = get_valid_field_diagram(ranges, valid_tickets)
        count = list(map(lambda x: x.count('1'), valid_field))
        index1 = i - 1
        index2 = count.index(i)
        swap_values_in_all_tickets(my_ticket, valid_tickets, index1, index2)

    used_fields = set()
    valid_field = get_valid_field_diagram(ranges, valid_tickets)
    field_dict = []

    for i, field in enumerate(valid_field):
        for j, value in enumerate(field):
            if value == '1' and j not in used_fields:
                used_fields.add(j)
                field_dict.append(j)
                break

    total = 1
    for i, value in enumerate(my_ticket):
        if ranges[field_dict[i]][4].startswith('departure'):
            total *= value
    print(total)

    # for r in ranges:
    #     print(r)
    # print()
    # print(my_ticket)
    # print()
    # for t in valid_tickets:
    #     print(t)
    # print()


if __name__ == '__main__':
    print()
    main()
