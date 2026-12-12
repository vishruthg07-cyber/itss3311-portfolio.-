# Student Grade Book Lookup (Assignment 4)

## What it does
Looks up a student by name in a grade book stored as a Python dictionary. If the student is found, it prints their grades, average, highest score, how many scores are above average, and the grades sorted from highest to lowest. If the name is not found, it offers to add the student and their scores.

**Skills:** dictionaries, lists, `sum()`, `len()`, `max()`, `sorted()`, loops, if/else.

## How to run it
```
python3 grade_book_lookup.py
```
Type a name such as `Carlos`, `Emma`, or `Priya`, or a new name to add a student.

## Screenshots
**Looking up an existing student**

![Grade book lookup for Carlos](screenshot_found.png)

**Adding a new student**

![Adding Jordan to the grade book](screenshot_added.png)

## Discussion
**Prompt:** *Why does it matter whether a function changes the original data or works on a copy?*

It matters whether a function changes the original data or works on a copy because you don't want to accidentally lose or change important information. In our grade book assignment, we used `sorted()` to display grades in order without changing the original list. In a real system like Canvas or Salesforce, changing the original records just to display them in a different order could cause incorrect information to be saved. Working with a copy keeps the original data safe while still allowing users to view it differently.

## AI and outside code
Claude (AI) helped organize this portfolio repo and write this README. The Python code is my own class work, and the screenshots are from my own runs of the program.
