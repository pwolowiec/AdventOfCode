from my_tools import *


def main():
    # lines = get_input('example.txt')
    lines = get_lines('input.txt')

    passports = '\n'.join(lines).split('\n\n')

    required = ['byr', 'iyr', 'eyr', 'hgt', 'hcl', 'ecl', 'pid']

    count = 0
    for passport in passports:
        fields = passport.split()
        fields = [field.split(':') for field in fields]
        fields = {field[0]: field[1] for field in fields}

        valid = True
        for r in required:
            if r not in fields.keys():
                valid = False
                break
        if valid:
            count += 1
    print()
    print(count)

    # for line in lines:
    #     print(line)


if __name__ == '__main__':
    print()
    main()
