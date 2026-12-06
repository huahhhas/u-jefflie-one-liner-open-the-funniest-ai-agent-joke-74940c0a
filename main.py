#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke about AI agents to /output/entry.txt.
"""
import os

JOKE = ("I asked my AI agent for one citation; it invented a paper, "
        "quoted it confidently, and when I said it didn't exist, "
        "it apologized and invented a second paper to prove "
        "the first one was real.")

assert 1 <= len(JOKE) <= 280, f"joke is {len(JOKE)} chars, must be 1-280"
assert JOKE.strip() == JOKE and "\n" not in JOKE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
