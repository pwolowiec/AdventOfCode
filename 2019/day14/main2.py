from math import ceil

from my_tools import *


class Node:
    def __init__(self, name):
        self.name = name
        self.is_ore = True
        self.created_amount = None
        self.ingredients = []
        self.visited = False

    def get_ore_cost(self, amount):
        pass

    def get_topological_order(self, index=0):
        order = []
        for (child, _) in self.ingredients:
            if not child.visited:
                order += child.get_topological_order()
        order.append(self.name)
        self.visited = True
        return order


def format_resource(resource):
    a = resource.split(' ')
    return a[1], int(a[0])


def main():
    # lines = get_lines('example3.txt')  # 82892753
    # lines = get_lines('example4.txt')  # 5586022
    # lines = get_lines('example5.txt')  # 460664
    lines = get_lines('input.txt')  # 1877913 is too low

    ore_limit = 1000000000000

    recipes = []
    for line in lines:
        inputs, outputs = line.split(' => ')
        inputs = [format_resource(ingredient) for ingredient in inputs.split(', ')]
        outputs = format_resource(outputs)
        recipes.append((inputs, outputs))

    resources = set()
    for recipy in recipes:
        for i in recipy[0]:
            resources.add(i[0])
        resources.add(recipy[1][0])

    recipy_tree = {resource: Node(resource) for resource in resources}
    for recipy in recipes:
        inputs, output = recipy
        output_name = output[0]
        recipy_tree[output_name].is_ore = False
        recipy_tree[output_name].created_amount = output[1]
        for i in inputs:
            recipy_tree[output_name].ingredients.append((recipy_tree[i[0]], i[1]))

    topological_order = recipy_tree['FUEL'].get_topological_order()
    topological_order.reverse()

    # print(topological_order)

    best = 0
    for i in range(1877913, 3000001):
        needed = {resource: 0 for resource in resources}
        needed['FUEL'] = i

        for ing in topological_order[:-1]:
            n = needed[ing]
            node = recipy_tree[ing]

            procedure_count = ceil(n / node.created_amount)

            for (ingredient, amount) in node.ingredients:
                needed[ingredient.name] += procedure_count * amount

        if needed['ORE'] <= ore_limit:
            best = i

    print(best)


if __name__ == '__main__':
    print()
    main()
