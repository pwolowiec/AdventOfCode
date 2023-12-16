from collections import namedtuple
from itertools import count


# Packet = namedtuple('Packet', ['version', 'type', ])

def main():
    # lines = get_input('example1.txt')  # ?, ?, ?, 16, 11, 23, 31
    lines = get_input('input.txt')

    for line in lines:
        print(line)

        packet = ''.join(hex_to_bin(c) for c in line)

        versions, rest = process_packet(packet)
        print(versions, rest)
        print(sum(versions))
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
    version, type_id, data = bin_to_dec(data[0:3]), bin_to_dec(data[3:6]), data[6:]
    # print(version, type_id, data)

    versions = [version]

    if type_id == 4:
        value, rest = extract_literal_value(data)
        return versions, rest
    else:
        length_type_id, data = int(data[0]), data[1:]
        length_length = 15 - 4 * length_type_id
        length, data = bin_to_dec(data[:length_length]), data[length_length:]

        if length_type_id == 1:
            for _ in range(length):
                next_versions, data = process_packet(data)
                versions += next_versions
        else:
            while length > 0:
                length -= len(data)
                next_versions, data = process_packet(data)
                length += len(data)
                versions += next_versions

        return versions, data


if __name__ == '__main__':
    print()
    main()
