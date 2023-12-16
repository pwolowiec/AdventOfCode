from my_tools import *


def main():
    lines = get_lines('input.txt')

    blocks = [lines[18 * x + 1:18 * x + 18] for x in range(14)]

    size = 14
    max_z_exp = [7, 7, 7, 6, 6, 6, 5, 5, 4, 4, 3, 2, 1, 0]

    zet = {0: ''}
    for block_index, block in enumerate(blocks[:size]):
        print(f'{block_index:2} {len(zet)}')
        z_limit = pow(26, max_z_exp[block_index])
        new_zet = dict()
        for w in range(9, 0, -1):
            for z in zet:
                variables = {'w': w, 'x': 0, 'y': 0, 'z': z}
                for line in block:
                    instruction, a, b = line.split()
                    if b in 'wxyz':
                        b = variables[b]
                    else:
                        b = int(b)
                    match instruction:
                        case 'add':
                            variables[a] += b
                        case 'mul':
                            variables[a] *= b
                        case 'div':
                            variables[a] //= b
                        case 'mod':
                            variables[a] %= b
                        case 'eql':
                            variables[a] = int(variables[a] == b)
                new_z = variables['z']
                if new_z < z_limit and new_z not in new_zet:
                    new_zet[new_z] = zet[z] + str(w)
        zet = new_zet
    print(f'{size:2} {len(zet)} {zet}')


if __name__ == '__main__':
    print()
    main()
