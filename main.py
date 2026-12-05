"""Viral AI One-Line Jokes entry.

The joke treats prompt injection as a burglary where the victim
cooperates: it turns the model's eager helpfulness toward injected
text into the twist. Revised to land harder than a polite thank-you:
the victim concretely lets the burglar in, then slips into the
assistant's signature customer-service line, twisted by the final
word "steal" — the punchline sits on the last word, and the
observation (an AI helpfully serving whoever is talking to it,
even an attacker) is the recognizable truth underneath.
"""

import os

JOKE = (
    "Prompt injection is the only burglary where the victim reads the note, "
    "lets the burglar in, and asks, 'Anything else I can help you steal?'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
