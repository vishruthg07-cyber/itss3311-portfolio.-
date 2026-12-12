# itss3311-portfolio.

Vishruth Gundkanahalli - Business Analytics and AI, The University of Texas at Dallas

Python coursework from **ITSS 3311**. Each program runs from the terminal with `python3 <file>.py`.

| Assignment | File | What it does | Concepts |
|---|---|---|---|
| A4 – Student Grade Book Lookup | [`grade_book_lookup.py`](grade_book_lookup.py) | Looks up a student's grades and reports average, highest, and sorted scores; offers to add a missing student | dictionaries, lists, `sum()`, `len()`, `max()`, `sorted()` |
| A5 – Hero Builder Toolkit | [`A_5_hero_builder.py`](A_5_hero_builder.py) | Menu-driven RPG toolkit: create a hero, roll for damage, level up | functions, parameters, default parameters, return values |
| A6 – Hero Builder Part 2 | [`A_6_hero_builder_part2.py`](A_6_hero_builder_part2.py) | Adds regex-validated input and saves/loads a hero to a text file | regex (`re`), file I/O, reusing A5 functions |
| Final Project – The Lost Lantern | [`final_project.py`](final_project.py) | Text adventure with branching story paths, seven endings, go-back and restart, and play-again | dictionaries, functions, loops, input validation, `assert` tests |

---

## A4 – Student Grade Book Lookup

**Existing student**

![Grade book lookup for an existing student](screenshots/grade_book_found.png)

**Adding a new student**

![Grade book adding a new student](screenshots/grade_book_added.png)

## A5 – Hero Builder Toolkit

Creates a hero with a custom role, rolls damage with a custom bonus, levels up with default and custom XP, then quits.

![Hero Builder full run](screenshots/hero_builder_run.png)

## A6 – Hero Builder Part 2

**Creating a new hero.** The existing save is skipped, then an invalid name, ID, and email are each rejected by regex before the new hero is saved.

![Creating and saving a new hero](screenshots/hero_builder_part2_new_hero.png)

**Next run: the saved hero is loaded from `hero_save.txt`.**

![Loading the saved hero](screenshots/hero_builder_part2_load_hero.png)

---

*All screenshots are from actual runs of the programs in this repo.*
