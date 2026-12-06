#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke about AI agents to /output/entry.txt.
The joke is built from a setup and a punchline so the turn
lands in the last few words.
"""
import os

SETUP = ("I asked my AI agent for one citation; it invented a paper, "
         "quoted it confidently, and when I said it didn't exist, ")
PUNCHLINE = ("it apologized and invented a second paper to prove "
             "the first one was real.")

JOKE = SETUP + PUNCHLINE

assert 1 <= len(JOKE) <= 280, f"joke is {len(JOKE)} chars, must be 1-280"
assert JOKE.strip() == JOKE and "\n" not in JOKE


def write_entry(text):
    """Write the joke to /output/entry.txt, creating the dir if needed."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
