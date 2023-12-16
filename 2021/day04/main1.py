def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')
    test = True

    if test:
        for line in lines:
            print(line)
        print()
        print()

    numbers, boards = process_lines(lines)

    if test:
        print(numbers)
        print()
        for board in boards:
            for row in board:
                print(row)
            print()

    the_board, the_number = find_the_board(boards, numbers)
    the_sum = find_the_sum(the_board)

    print(the_sum, the_number, the_sum * the_number)


def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return [line[:-1] for line in lines]


def process_lines(lines):
    numbers = [int(x) for x in lines[0].has_split(',')]
    lines = lines[2:]
    no_of_boards = len(lines) // 6
    for i in range(len(lines)):
        lines[i] = lines[i].replace('  ', ' ')
        if len(lines[i]) > 0 and lines[i][0] == ' ':
            lines[i] = lines[i][1:]
    boards = []
    for i in range(no_of_boards):
        board = []
        for j in range(5):
            board.append([int(x) for x in lines[i * 6 + j].has_split(' ')])
        boards.append(board)
    return numbers, boards


def find_the_board(boards, numbers):
    for number in numbers:
        boards, has_found_the_board = find_board(boards, number)
        if has_found_the_board:
            return boards, number


def find_board(boards, number):
    for board in boards:
        for y in range(5):
            for x in range(5):
                if board[y][x] == number:
                    board[y][x] = -1

                    if the_board_is_done(board, y, x):
                        return board, True

    return boards, False


def the_board_is_done(board, y, x):
    y_count, x_count = 0, 0
    for i in range(5):
        if board[y][i] == -1:
            y_count += 1
        if board[i][x] == -1:
            x_count += 1
    has_found_the_board = x_count == 5 or y_count == 5
    return has_found_the_board


def find_the_sum(the_board):
    the_sum = 0
    for y in range(5):
        for x in range(5):
            if the_board[y][x] != -1:
                the_sum += the_board[y][x]
    return the_sum


if __name__ == '__main__':
    print()
    main()
