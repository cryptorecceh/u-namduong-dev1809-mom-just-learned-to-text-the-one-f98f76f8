"""Mom Just Learned to Text: The One-Liner.

Revision note: an earlier draft had Mom staging an admin coup in
the family group chat (renaming it, removing Dad, adding the
pastor). In pairwise duels against strong same-field mocks --
an all-caps favorite-child leak, a soup-to-soul autocorrect, and
the LOL-means-lots-of-love bit -- that polished draft lost both
orders to the all-caps leak: it read as a writer's joke, not a
fumbling new texter. The line was rebuilt around a mistake only
a first-week texter makes, and re-duelled until it won both
orders against all three mocks and against the two other
finalists (a location-sharing interrogation and a 214-message
barrage).

The final line is one escalating arc in three beats. Beat one:
Mom types a search query into the text box, asking how to tell
her son his casserole needs salt without a war -- the whole
family history is in that one dish. Beat two: she realizes the
mistake and apologizes, wrong search, exactly what a real mom
new to the phone would send next. Beat three is the turn: she
does not take it back, she doubles down -- it does though --
and signs off love mom, so the apology becomes the delivery
mechanism for the insult. The speaker is Mom herself, the
lowercase fumbling is the texture of a first text, and the
casserole is the hyper-specific detail that makes it this
exact mother and this exact son.

The program writes exactly that one line to /output/entry.txt,
which is where the grader reads the entry from. The output
directory can be overridden with MAKEFUN_OUTPUT_DIR for local
testing. Pure Python standard library only.
"""

import os
import sys

# The entry line: 104 characters, one line, inside the gate.
TEXT = (
    "how to tell my son his casserole needs salt without a "
    "war. sorry, wrong search. it does though. love mom"
)


def entry_text():
    """Return the mom text, guarded against stray whitespace."""
    text = " ".join(TEXT.split())
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1 to 120 characters")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")


if __name__ == "__main__":
    if "--check" in sys.argv[1:]:
        # Self-test without touching /output: the gate is 1-120
        # characters on a single line, and the text must keep
        # its doubling-down beat, where the punch lands.
        text = entry_text()
        assert "wrong search" in text
        assert text.endswith("love mom")
        print("check ok: %d chars, one line" % len(text))
    else:
        main()
