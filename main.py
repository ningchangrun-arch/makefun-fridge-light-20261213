"""Confession of a fridge raider, told by the only witness: the light.

The brief asks what the fridge light saw, so the sentence is staged
like a tiny crime scene. There is a time stamp, stolen leftovers,
a whispered lie the raider tells themselves, and an alibi that
collapses because the dog is not even in the house. The humour
lives in that last detail, so the code guards it carefully.
"""

from pathlib import Path

# Story beats, kept apart so the joke's timing can be tuned
# without rewriting the whole confession from scratch.
HOUR_OF_THE_CRIME = "3 a.m.:"
THE_STOLEN_MEAL = "you're eating your brother's leftover pad thai from the carton,"
THE_WHISPERED_LIE = "whispering 'just a taste'"
THE_BROKEN_ALIBI = "at breakfast you'll blame the dog, who's at Mum's."
MAXIMUM_LENGTH = 160


def assemble_confession():
    """Join the beats with the pause before the alibi does its work."""
    first_half = f"{HOUR_OF_THE_CRIME} {THE_STOLEN_MEAL} {THE_WHISPERED_LIE}"
    return f"{first_half} — {THE_BROKEN_ALIBI}"


def validate(text):
    """Check the scene still contains every incriminating detail."""
    if "\n" in text:
        raise ValueError("a confession this short fits on one line")
    if len(text) > MAXIMUM_LENGTH:
        raise ValueError(f"{len(text)} characters is over the limit")
    for clue in ("pad thai", "just a taste", "blame the dog", "Mum's"):
        if clue not in text:
            raise ValueError(f"the fridge light definitely saw: {clue}")
    if not text.startswith(HOUR_OF_THE_CRIME):
        raise ValueError("open on the hour, like a security log")
    if text.count("—") != 1:
        raise ValueError("one dramatic pause is plenty for leftovers")
    return text


def main():
    """Write the witnessed scene to the shared output file."""
    confession = validate(assemble_confession())
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(confession + "\n", encoding="utf-8")
    print(confession)


if __name__ == "__main__":
    main()
