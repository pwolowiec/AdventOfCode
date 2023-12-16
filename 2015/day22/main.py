import math

from collections import namedtuple

Character = namedtuple('Character',
                       ['name', 'health', 'mana', 'shield', 'shield_time', 'poison_time', 'recharge_time', 'actions'])
Spell = namedtuple('Spell',
                   ['name', 'cost', 'heal', 'damage', 'poison_time', 'shield_time', 'recharge_time'])
shield_value = 7
poison_damage = 3
recharge_value = 101


def main():
    spells = [
        Spell('Missile ', 53, 0, 4, 0, 0, 0),
        Spell('Drain   ', 73, 2, 2, 0, 0, 0),
        Spell('Shield  ', 113, 0, 0, 0, 6, 0),
        Spell('Poison  ', 173, 0, 0, 6, 0, 0),
        Spell('Recharge', 229, 0, 0, 0, 0, 5),
    ]

    # Part1:
    # player = Character('player', 50, 500, 0, 0, 0, 0, spells)
    # boss = Character('boss', 51, 0, 0, 0, 0, 0, [Spell('Attack', 0, 0, 9, 0, 0, 0)])

    # Part2:
    player = Character('player', 49, 500, 0, 0, 0, 0, spells)
    boss = Character('boss', 51, 0, 0, 0, 0, 0, [Spell('Attack', 0, 0, 10, 0, 0, 0)])

    fight(player, boss, 0, [math.inf])


def apply_passive_effects(character):
    health = character.health
    if character.poison_time > 0:
        health -= poison_damage

    mana = character.mana
    if character.recharge_time > 0:
        mana += recharge_value

    shield = 0
    if character.shield_time > 0:
        shield = shield_value

    shield_time = max(0, character.shield_time - 1)
    poison_time = max(0, character.poison_time - 1)
    recharge_time = max(0, character.recharge_time - 1)

    return Character(character.name, health, mana, shield, shield_time, poison_time, recharge_time, character.actions)


def can_use_actions(attacker, defender, action):
    if attacker.mana < action.cost:
        return False
    if attacker.shield_time > 0 and action.shield_time > 0:
        return False
    if defender.poison_time > 0 and action.poison_time > 0:
        return False
    if attacker.recharge_time > 0 and action.recharge_time > 0:
        return False

    return True


def apply_action_effects_to_attacker(character, action):
    health = character.health + action.heal
    mana = character.mana - action.cost
    shield = 0
    shield_time = max(character.shield_time, action.shield_time)
    poison_time = character.poison_time
    recharge_time = max(character.recharge_time, action.recharge_time)

    return Character(character.name, health, mana, shield, shield_time, poison_time, recharge_time, character.actions)


def apply_action_effects_to_defender(character, action):
    damage = action.damage - character.shield
    health = character.health - damage
    mana = character.mana
    shield = 0
    shield_time = character.shield_time
    poison_time = max(character.poison_time, action.poison_time)
    recharge_time = character.recharge_time

    return Character(character.name, health, mana, shield, shield_time, poison_time, recharge_time, character.actions)


def fight(attacker, defender, total_mana_cost, best_mana_cost):
    if total_mana_cost >= best_mana_cost[0]:
        return

    attacker = apply_passive_effects(attacker)
    if attacker.health <= 0:
        if attacker.name == 'boss':
            print(total_mana_cost)
            best_mana_cost[0] = total_mana_cost
        return

    defender = apply_passive_effects(defender)
    if defender.health <= 0:
        if defender.name == 'boss':
            print(total_mana_cost)
            best_mana_cost[0] = total_mana_cost
        return

    for action in attacker.actions:
        if can_use_actions(attacker, defender, action):
            fight(
                apply_action_effects_to_defender(defender, action),
                apply_action_effects_to_attacker(attacker, action),
                total_mana_cost + action.cost,
                best_mana_cost
            )


if __name__ == '__main__':
    print()
    main()
