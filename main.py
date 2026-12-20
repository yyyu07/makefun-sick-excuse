"""A one-line sick-day excuse with an escalating tech mishap.

Design notes for the joke
-------------------------
The line is built as a tiny three-beat escalation. Beat one is the
ordinary, believable setup: the speaker simply cannot come in today.
Beat two introduces a bodily event that is harmless but violent in
miniature, a sneeze described as forceful enough to register as an
impact. Beat three hands the consequences to an automated system: a
smartwatch crash-detection feature, designed for genuine emergencies,
treats the sneeze as a car crash and starts alerting emergency
contacts.

That final beat does most of the comic work. It converts a private,
slightly embarrassing moment into a public incident that the speaker
now has to manage, which gives the absence a second, funnier reason:
even if the sneeze itself passes, untangling the false alarm will
take the morning. The present-tense ending keeps the situation
unresolved, so the reader imagines worried relatives receiving alerts
while the speaker is still reaching for a tissue.

The excuse also stays deliberately short. A single sentence with no
medical detail feels like a message typed quickly between sneezes,
and the hard character limit enforced below keeps the entry honest
to that format.
"""

import os

# The entry itself. Kept verbatim: every word carries part of the
# escalation, and trimming any clause would flatten the punchline.
TEXT = "I can't come in today: I sneezed so hard my smartwatch detected a car crash and is currently notifying my emergency contacts."

# Competition constraint: the excuse must fit in one short line.
MAX_LENGTH = 160

# Where the finished entry is delivered for judging.
OUTPUT_DIRECTORY = "/output"
OUTPUT_FILENAME = "entry.txt"


def measure(text):
    """Return the character count that the limit is judged against."""
    return len(text)


def headroom(text):
    """Return how many characters remain before the limit is hit.

    A positive result means the line still fits with room to spare;
    the current entry leaves a comfortable margin, which is part of
    why it reads as a hasty message rather than a crafted paragraph.
    """
    return MAX_LENGTH - measure(text)


def validate(text):
    """Check the entry is present, single-line, and within the limit.

    Raising here, rather than silently truncating, protects the joke:
    a cut-off ending would lose the emergency-contacts payoff, so a
    loud failure is preferable to a quietly ruined line.
    """
    if not text.strip():
        raise ValueError("entry text must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must stay on a single line")
    length = measure(text)
    if headroom(text) < 0:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (length, MAX_LENGTH)
        )
    return length


def output_path():
    """Assemble the destination path from its two named parts."""
    return os.path.join(OUTPUT_DIRECTORY, OUTPUT_FILENAME)


def write_entry(text):
    """Write the entry, with a trailing newline, to the output file.

    A filesystem failure is tolerated rather than fatal: the printed
    line on stdout still carries the entry, so the run should not
    crash just because the output directory is unavailable.
    """
    try:
        os.makedirs(OUTPUT_DIRECTORY, exist_ok=True)
        with open(output_path(), "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        pass


def main():
    """Validate the excuse, deliver it to disk, and print it."""
    validate(TEXT)
    write_entry(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
