from functools import reduce


def main():
    # lines = get_input('example2.txt')  # 3, 54, 7, 9, 1, 0, 0, 1
    lines = get_input('input.txt')

    for line in lines:
        print(line)

        packet = ''.join(hex_to_bin(c) for c in line)

        value, rest = process_packet(packet)
        print(value)
        print()


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


def hex_to_bin(h):
    return bin(int(h, 16))[2:].zfill(4)


def bin_to_dec(b):
    return int(b, 2)


def extract_literal_value(data):
    bits = ''
    while True:
        block, data = data[:5], data[5:]
        bits += block[1:]
        if block[0] == '0':
            return bin_to_dec(bits), data


def process_packet(data):
    _, type_id, data = bin_to_dec(data[:3]), bin_to_dec(data[3:6]), data[6:]
    # print(type_id, data)

    if type_id == 4:
        return extract_literal_value(data)
    else:
        values = []

        length_type_id, data = int(data[0]), data[1:]
        length_length = 15 - 4 * length_type_id
        length, data = bin_to_dec(data[:length_length]), data[length_length:]

        if length_type_id == 0:
            while length > 0:
                length -= len(data)
                sub_value, data = process_packet(data)
                length += len(data)
                values.append(sub_value)
                if length < 0:
                    print('!')
        else:
            for _ in range(length):
                sub_value, data = process_packet(data)
                values.append(sub_value)

        if type_id == 0:
            return sum(values), data
        if type_id == 1:
            return reduce((lambda x, y: x * y), values), data
        if type_id == 2:
            return min(values), data
        if type_id == 3:
            return max(values), data
        if type_id == 5:
            if values[0] > values[1]:
                return 1, data
            return 0, data
        if type_id == 6:
            if values[0] < values[1]:
                return 1, data
            return 0, data
        if type_id == 7:
            if values[0] == values[1]:
                return 1, data
            return 0, data


if __name__ == '__main__':
    print()
    main()
