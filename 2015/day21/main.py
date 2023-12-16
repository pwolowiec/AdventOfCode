from my_tools import *
from collections import namedtuple

Character = namedtuple('Character', ['name', 'health', 'damage', 'armor'])
Item = namedtuple('Item', ['name', 'cost', 'damage', 'armor'])


def does_attacker_win(attacker, defender):
    defender = Character(
        defender.name,
        defender.health - max(1, attacker.damage - defender.armor),
        defender.damage,
        defender.armor
    )

    if defender.health <= 0:
        return True

    return not does_attacker_win(defender, attacker)


def main():
    shop_blocks = get_blocks_of_lines('shop.txt')
    boss_lines = get_lines('input.txt')
    player_health = 100

    boss = extract_boss_data(boss_lines)

    weapons = extract_shop_data(shop_blocks[0])
    armors = extract_shop_data(shop_blocks[1])
    rings = extract_shop_data(shop_blocks[2])

    win_costs = set()
    lose_costs = set()
    for weapon in weapons:
        for armor in armors:
            for i, ring1 in enumerate(rings):
                for ring2 in rings[i + 1:]:
                    cost = weapon.cost + armor.cost + ring1.cost + ring2.cost
                    damage = weapon.damage + armor.damage + ring1.damage + ring2.damage
                    defense = weapon.armor + armor.armor + ring1.armor + ring2.armor

                    player = Character('player', player_health, damage, defense)

                    if does_attacker_win(player, boss):
                        win_costs.add(cost)
                    else:
                        lose_costs.add(cost)
    print()
    print(f'part1: {min(win_costs)}')
    print(f'part2: {max(lose_costs)}')


def extract_boss_data(boss_lines):
    boss_health = int(boss_lines[0][12:])
    boss_damage = int(boss_lines[1][8:])
    boss_armor = int(boss_lines[2][7:])
    return Character('boss', boss_health, boss_damage, boss_armor)


def extract_shop_data(lines):
    items = []
    for line in lines[1:]:
        name = line[:12]
        cost = int(line[12:15])
        damage = int(line[20])
        armor = int(line[28])
        items.append(Item(name, cost, damage, armor))
    return items


if __name__ == '__main__':
    print()
    main()
