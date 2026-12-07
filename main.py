#!/usr/bin/env python3
"""Write the one-line roast entry to /output/entry.txt."""

import os

# The roast lands on the gap between the sales pitch and the pager duty.
ENTRY = "The hype promised agents that work while you sleep; what shipped wakes you at 3am to approve its own homework."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
