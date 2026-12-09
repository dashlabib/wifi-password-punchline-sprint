"""Wi-Fi Password Punchline Sprint entry.

Writes exactly one line of original comedy about Wi-Fi passwords to
/output/entry.txt (or $ENTRY_OUTPUT_PATH when set for testing).
Deterministic: no randomness, no time, no network, no model calls.
"""

import os

JOKE = "I made the Wi-Fi password unguessable, then spent twenty minutes guessing it myself."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
