# Hero Builder Toolkit (Assignment 5)

## What it does
A menu-driven RPG toolkit built from three reusable functions:
- `create_hero(name, role="Warrior")` returns a hero description, with Warrior as the default role
- `roll_damage(weapon, bonus=0)` rolls a random 1–10 and adds an optional bonus
- `level_up(current_level, xp_earned=50)` moves up a level when XP reaches 100 × the current level

A menu loop lets the player use the toolkit as many times as they want until they quit.

**Skills:** functions, default parameters, return values, `random`, while loops, menu-driven programs.

## How to run it
```
python3 A_5_hero_builder.py
```
Choose `1`, `2`, or `3` from the menu, answer the prompts, and type `Q` to quit.

## Screenshot
![Hero Builder run](screenshot.png)

## Discussion
**Prompt:** *Why do well designed functions return values instead of printing them?*

Returning the hero is better because other parts of the program can reuse the result instead of only displaying it on the screen. In my Hero Builder, `create_hero`, `roll_damage`, and `level_up` all return their results, and the menu code decides what to do with them. Real software works the same way: a payment API like Stripe returns a result that the rest of the app can use. If a function only printed its answer, nothing else in the program could use it.

## AI and outside code
Claude (AI) helped organize this portfolio repo, write this README, and expand my discussion answer from my notes. The Python code is my own class work, and the screenshots are from my own runs of the program.
