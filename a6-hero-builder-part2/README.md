# Hero Builder Part 2 (Assignment 6)

## What it does
Extends the Hero Builder with input validation and saving:
- Regular expressions check the hero name (letters and spaces only), hero ID (3 letters + 3 digits, like `ZAR123`), and guild email, and the program keeps asking until each one is valid.
- The finished hero is saved to a text file. On the next run, the program finds the save and offers to load the hero back.

**Skills:** regular expressions (`re.fullmatch`), input re-prompting, file reading and writing, `try`/`except FileNotFoundError`.

## How to run it
```
python3 A_6_hero_builder_part2.py
```
Enter a name, ID, and email. Run it a second time to load the saved hero. The save file path is set in the code (`/Users/vishruth/hero_save.txt`), so change it to a folder on your own computer before running.

## Screenshots
**Creating a new hero:** an invalid name, ID, and email are each rejected before the hero is saved.

![Creating and saving a new hero](screenshot_new_hero.png)

**Next run: the saved hero is loaded.**

![Loading the saved hero](screenshot_load_hero.png)

## Discussion
_TODO: 3-4 sentences in my own words answering this project's Career Map discussion prompt, tied to its real-world parallel._

## AI and outside code
Claude (AI) helped organize this portfolio repo and write this README. The Python code is my own class work, and the screenshots are from my own runs of the program.
