from hashlib import md5

from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    salt = lines[0]

    print(solve(salt, get_hash1))
    print(solve(salt, get_hash2))


def solve(salt, get_hash):
    counter = 0
    hashes = []
    for value in range(1000):
        hashes.append(get_hash(salt, value))
    for value in integers_from(0):
        hashes.append(get_hash(salt, value + 1000))
        m = get_triplet(hashes[value])
        if m and any(m * 5 in h for h in hashes[value + 1:value + 1001]):
            counter += 1
            if counter == 64:
                return value


def get_triplet(h):
    m = next(re.finditer('([0-9a-f])\\1{2}', h), False)
    if not m:
        return False
    return m.group()[0]


def get_hash1(salt, value):
    return md5((salt + str(value)).encode()).hexdigest()


def get_hash2(salt, value):
    h = md5((salt + str(value)).encode()).hexdigest()
    for _ in range(2016):
        h = md5(h.encode()).hexdigest()
    return h


if __name__ == '__main__':
    print()
    main()
