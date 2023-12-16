from my_tools import *


def is_valid(fields):
    if 'byr' not in fields or not 1920 <= int(fields['byr']) <= 2002:
        return False

    if 'iyr' not in fields or not 2010 <= int(fields['iyr']) <= 2020:
        return False

    if 'eyr' not in fields or not 2020 <= int(fields['eyr']) <= 2030:
        return False

    if 'hgt' not in fields:
        return False
    hgt = fields['hgt']
    if hgt[-2:] == 'cm' and 150 <= int(hgt[:-2]) <= 193:
        pass
    elif hgt[-2:] == 'in' and 59 <= int(hgt[:-2]) <= 76:
        pass
    else:
        return False

    if 'hcl' not in fields:
        return False
    hcl = fields['hcl']
    if hcl[0] != '#' or len(hcl) != 7:
        return False
    for h in hcl[1:]:
        if not (h.islower() or '0' <= h <= '9'):
            return False

    if 'ecl' not in fields or fields['ecl'] not in ['amb', 'blu', 'brn', 'gry', 'grn', 'hzl', 'oth']:
        return False

    if 'pid' not in fields or len(fields['pid']) != 9 or not str(fields['pid']).isdigit():
        return False

    return True


def main():
    # lines = get_input('example2.txt')
    lines = get_lines('input.txt')

    passports = '\n'.join(lines).split('\n\n')

    count = 0
    for passport in passports:
        fields = passport.split()
        fields = [field.split(':') for field in fields]
        fields = {field[0]: field[1] for field in fields}

        if is_valid(fields):
            count += 1
    print()
    print(count)

    # for line in lines:
    #     print(line)


if __name__ == '__main__':
    print()
    main()
