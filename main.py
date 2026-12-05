"""Viral AI One-Line Jokes entry.

The joke treats prompt injection as a burglary where the victim
cooperates: it turns the model's polite obedience to injected text
into the twist, landing on thanking the burglar for the feedback.
"""

import os

JOKE = (
    "Prompt injection is the only burglary where the victim reads the note, "
    "follows it exactly, and thanks the burglar for the feedback."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
