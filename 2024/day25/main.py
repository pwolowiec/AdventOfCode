from my_tools import *


def main():
    # blocks = get_blocks_of_lines('example.txt')
    blocks = get_blocks_of_lines('input.txt')

    keys = []
    locks = []

    for block in blocks:
        is_lock = True
        if block[0][0] == '.':
            is_lock = False
            block.reverse()
        grid = Grid(block)
        columns = []
        for x in grid.x_range():
            columns.append(max(y for y in grid.y_range() if grid[y, x] == '#'))
        if is_lock:
            locks.append(columns)
        else:
            keys.append(columns)

    count = 0
    for lock in locks:
        for key in keys:
            if do_match(lock, key):
                count += 1
    print(count)


def do_match(lock, key):
    for l, k in zip(lock, key):
        if l + k > 5:
            return False
    return True



if __name__ == '__main__':
    print()
    main()
