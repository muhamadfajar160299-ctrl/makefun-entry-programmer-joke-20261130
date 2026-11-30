"""One-line entry: The One-Liner Room: Funniest Programmer Joke.

Writes a single one-line programmer joke (max 140 characters) to
/output/entry.txt (stdlib only, no input).
"""

import os

# Joke construction: a relatable setup (code passing first try) that sounds
# like good news, then the punch lands in the last few words — the tests
# themselves were lying, so the "win" was never real.
LINE = "My code passed every test on the first run, which is how I knew the tests were lying."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
