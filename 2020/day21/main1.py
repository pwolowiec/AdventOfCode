from copy import copy

from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    all_ingredients = []
    ingredient_dict = dict()
    for line in lines:
        line = line[:-1]
        ingredients, allergens = line.split(' (contains ')
        ingredients = set(ingredients.split(' '))
        for i in ingredients:
            all_ingredients.append(i)
        allergens = allergens.split(', ')
        for allergen in allergens:
            if allergen in ingredient_dict:
                ingredient_dict[allergen] &= ingredients
            else:
                ingredient_dict[allergen] = copy(ingredients)

    problematic_ingredients = set()
    for ingredients in ingredient_dict.values():
        problematic_ingredients |= ingredients

    count = 0
    for i in all_ingredients:
        if i not in problematic_ingredients:
            count += 1
    print(count)


if __name__ == '__main__':
    print()
    main()
