from my_tools import *
import itertools


def process(lines):
    ingredients = {}
    for line in lines:
        name, line = line.split(': capacity ')
        capacity, line = line.split(', durability ')
        durability, line = line.split(', flavor ')
        flavor, line = line.split(', texture ')
        texture, calories = line.split(', calories ')

        ingredients[name] = (int(capacity), int(durability), int(flavor), int(texture), int(calories))
    return ingredients


def sub(t):
    a, b = t
    return b - a


def mul(t):
    a, b = t
    return a * b


def main():
    # lines = get_lines('example.txt')
    lines = get_lines('input.txt')

    # is_counting_calories = False
    is_counting_calories = True
    acceptable_calories = 500

    ingredients = process(lines)
    size = 100
    no_of_props = 4
    calories_index = no_of_props
    no_of_ingredients = len(ingredients)

    best = 0
    for split_points in itertools.combinations_with_replacement(range(size), no_of_ingredients - 1):
        split_points = [0] + list(split_points) + [size]
        amounts = list(map(sub, zip(split_points, split_points[1:])))

        calories = 0
        for ingredient, amount in zip(ingredients.values(), amounts):
            calories += amount * ingredient[calories_index]
        if is_counting_calories and calories != acceptable_calories:
            continue

        recipe_value = 1
        for prop in range(no_of_props):
            prop_value = 0
            for ingredient, amount in zip(ingredients.values(), amounts):
                prop_value += amount * ingredient[prop]
            prop_value = max(prop_value, 0)

            recipe_value *= prop_value

        best = max(best, recipe_value)
    print(best)


if __name__ == '__main__':
    print()
    main()
