from copy import copy

from my_tools import *


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    ingredient_dict = dict()
    for line in lines:
        line = line[:-1]
        ingredients, allergens = line.split(' (contains ')
        ingredients = set(ingredients.split(' '))
        allergens = allergens.split(', ')
        for allergen in allergens:
            if allergen in ingredient_dict:
                ingredient_dict[allergen] &= ingredients
            else:
                ingredient_dict[allergen] = copy(ingredients)

    queue = []
    for allergen, ingredients in ingredient_dict.items():
        if len(ingredients) == 1:
            queue.append(allergen)

    while len(queue) > 0:
        allergen = queue.pop(0)
        ingredient = list(ingredient_dict[allergen])[0]
        for a, i in ingredient_dict.items():
            if a != allergen:
                if ingredient in i:
                    i.remove(ingredient)
                    if len(i) == 1:
                        queue.append(a)

    allergens = list(ingredient_dict.keys())
    allergens.sort()

    s = ','.join(list(ingredient_dict[allergen])[0] for allergen in allergens)
    print(s)


if __name__ == '__main__':
    print()
    main()
