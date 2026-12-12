# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 5: Hero Builder Toolkit
# Student Name: Vishruth Gundkanahalli
# Date: October 4th 2026
# File: hero_builder.py
#
# Description:
# A menu-driven RPG toolkit: create a hero, roll for damage,
# and level up. No recursion anywhere in this program.
# Uses: functions, parameters, default parameters, return values
# =========================================================
import random


def create_hero(name, role="Warrior"):
    return name + " the " + role


def roll_damage(weapon, bonus=0):
    base = random.randint(1, 10)
    total = base + bonus
    return total, weapon + " deals " + str(base) + " + " + str(bonus) + " bonus = " + str(total) + " damage!"


# A hero needs 100 XP per current level to advance (level 2 needs 200 XP).
def level_up(current_level, xp_earned=50):
    xp_needed = current_level * 100

    if xp_earned >= xp_needed:
        return current_level + 1
    else:
        return current_level


playing = True
while playing:
    print()
    print("1) Create a Hero")
    print("2) Roll for Damage")
    print("3) Level Up")
    print("Q) Quit")
    choice = input("Choose an option: ").strip()

    if choice == "1":
        name = input("Enter a name: ")
        default = input("Use default role (Warrior)? (Y/N): ")

        if default.upper() == "Y":
            hero = create_hero(name)
        else:
            role = input("Enter role: ")
            hero = create_hero(name, role)

        print(hero + " has entered the realm!")

    elif choice == "2":
        weapon = input("Enter a weapon: ")
        default = input("Use default bonus (0)? (Y/N): ")

        if default.upper() == "Y":
            damage, message = roll_damage(weapon)
        else:
            bonus = int(input("Enter bonus: "))
            # Unpack the damage total and the message returned by roll_damage
            damage, message = roll_damage(weapon, bonus)

        print(message)

    elif choice == "3":
        current_level = int(input("Enter current level: "))
        default = input("Use default XP (50)? (Y/N): ")

        if default.upper() == "Y":
            new_level = level_up(current_level)
        else:
            xp_earned = int(input("Enter XP earned: "))
            new_level = level_up(current_level, xp_earned)

        print("New level:", new_level)

    elif choice.upper() == "Q":
        print("Farewell, adventurer!")
        playing = False

    else:
        print("Invalid option -- please choose 1, 2, 3, or Q.")
