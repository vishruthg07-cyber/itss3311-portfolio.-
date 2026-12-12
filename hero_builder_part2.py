# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 6: Hero Builder Part 2
# Student Name: Vishruth Gundkanahalli
# Date: 10/12/26
# File: hero_builder_part2.py
#
# Description:
# Extends A5's Hero Builder with regex-validated input and
# file-based save/load for a single hero.
# Uses: regex (re), file I/O (open), functions from A5
# =========================================================
import os
import re
import random

# Save file lives next to this script, so it works on any computer
SAVE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hero_save.txt")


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


# Letters and spaces only
def is_valid_name(name):
    return bool(re.fullmatch(r"[A-Za-z ]+", name))


# Exactly 3 letters followed by 3 digits, e.g. ZAR123
def is_valid_id(code):
    return bool(re.fullmatch(r"[A-Za-z]{3}\d{3}", code))


# something@something.something with no spaces or extra @ signs
def is_valid_email(email):
    return bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email))


loaded = False
try:
    # Open the save file in read mode; if it doesn't exist yet, FileNotFoundError is raised
    with open(SAVE_FILE, "r") as f:
        saved_info = f.read().strip().split(",")

    choice = input("A saved hero was found. Load " + saved_info[0] + "? (Y/N): ")
    if choice.upper() == "Y":
        print("Welcome back, " + create_hero(saved_info[0], saved_info[1])
              + "! (ID: " + saved_info[2] + ", Email: " + saved_info[3] + ")")
        loaded = True
except FileNotFoundError:
    print("No saved hero on file. Time to create a new one!")

if not loaded:
    name = input("Enter hero name: ")
    while not is_valid_name(name):
        print("That name won't work -- use letters and spaces only. Please try again.")
        name = input("Enter hero name: ")

    hero_id = input("Enter hero ID (3 letters + 3 digits, e.g. ZAR123): ")
    while not is_valid_id(hero_id):
        print("That ID won't work -- it must be 3 letters followed by 3 digits. Please try again.")
        hero_id = input("Enter hero ID (3 letters + 3 digits, e.g. ZAR123): ")

    email = input("Enter guild email: ")
    while not is_valid_email(email):
        print("That email won't work -- use the format name@domain.com. Please try again.")
        email = input("Enter guild email: ")

    role = "Warrior"
    description = create_hero(name, role)
    print(description + " has entered the realm!")

    # Open in write mode ("w") to save name, role, ID, and email as one comma-separated line
    with open(SAVE_FILE, "w") as f:
        f.write(name + "," + role + "," + hero_id + "," + email)
    print("Your hero has been saved!")
