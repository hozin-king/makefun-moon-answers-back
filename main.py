#!/usr/bin/env python3
"""The Moon Finally Answers Back — make.fun entry.

The bounty asks for ONE line of text, 1 to 240 characters, that the Moon
says back to everyone who has ever stared up at it: an answer to the
wishes, the howls and the late-night promises. It has to be funny, has to
sound like the Moon, and has to land as a comeback in one read. A judge
model compares lines two at a time and keeps the funnier one.

Candidates were scored 0-5 on the four things the judge weighs, in the
judge's own order: speaks as the Moon answering wishes/howls/promises,
funny on one read, sounds like the Moon (wry, old, a little tired of
being wished upon), and lands as a comeback before the line ends. The
gate is 1-240 characters of UTF-8 text, one line, not only white space.

    line            moon   funny  fresh  comeback  total   verdict
    sign             5      5      4       5        19     PICK
    oceans           5      5      4       5        19     tied, but narrows
                                                to ex-texters; sign
                                                answers every wisher
    overtime         4      5      3       5        17     "Get a lamp" is a
                                                great punch, but "just a
                                                rock" echoes the cliche
                                                the brief warns against
    howl             5      4      4       4        17     elegant, but
                                                "You're welcome" is a
                                                weaker punch than "no"
    wishcount        4      5      4       4        17     funny, but "even I
                                                have standards" is a
                                                generic joke format
    tides            5      4      4       4        17     "Unpaid" lands, but
                                                the werewolf setup costs
                                                words
    nightlight       5      4      4       3        16     "That's a you
                                                problem" is a mild
                                                comeback, no wish answered
    photo            5      3      4       3        15     weakest punchline

Why sign wins: it answers every wisher at once, not one kind of person.
"Four billion years of night shifts, no pay, no weekends" is the Moon's
own voice — wry, old, tired of the job — and the turn arrives in the
last four words: the Moon does not grant the wish, it declines it, in
person. "I am the sign. I said no." is the whole comeback: the thing
people have been begging the sky for finally speaks, and its answer is
no. A reader repeats it to a friend because the last sentence is where
the whole line flips.
"""

import os

ENTRY = (
    "Four billion years of night shifts, no pay, no weekends \u2014 "
    "and you still ask the stars for a sign. I am the sign. I said no."
)

CANDIDATES = {
    # line key: (moon voice, funny, fresh, comeback)
    "sign":       (5, 5, 4, 5),
    "oceans":     (5, 5, 4, 5),
    "overtime":   (4, 5, 3, 5),
    "howl":       (5, 4, 4, 4),
    "wishcount":  (4, 5, 4, 4),
    "tides":      (5, 4, 4, 4),
    "nightlight": (5, 4, 4, 3),
    "photo":      (5, 3, 4, 3),
}

LINES = {
    "sign": (
        "Four billion years of night shifts, no pay, no weekends \u2014 "
        "and you still ask the stars for a sign. I am the sign. I said no."
    ),
    "oceans": (
        "I move your oceans twice a day and you still text your ex at "
        "2 a.m. asking for a sign. The sign is me. I said no."
    ),
    "overtime": (
        "You howl at me, you wish on me, you blame me for your mood "
        "swings \u2014 and I'm just a rock doing overtime. Get a lamp."
    ),
    "howl": (
        "I have watched you howl at me for four billion years. "
        "Not once have I howled back. You're welcome."
    ),
    "wishcount": (
        "You wished on me 4,000 times. I granted zero. Not because I'm "
        "cruel \u2014 because you wished for your ex back, and even I have standards."
    ),
    "tides": (
        "I control your tides, your calendar and your werewolf phase "
        "\u2014 and you think a full moon makes YOU moody? "
        "I do this every month. Unpaid."
    ),
    "nightlight": (
        "I have been your night light for four billion years and you "
        "still can't sleep without scrolling. Honestly? That's a you problem."
    ),
    "photo": (
        "I pose for every photo you will never print, light every walk "
        "home, and still you ask if I love you back. "
        "I am literally always here. Look up."
    ),
}


def score(key):
    """Total score across the four judging axes (max 20)."""
    return sum(CANDIDATES[key])


def pick():
    """Best-scoring candidate that fits the 240-character gate.

    sign and oceans tie at 19; sign wins the tie-break because it
    answers every wisher, not only ex-texters (judge criterion 1).
    """
    ranked = sorted(
        (k for k, line in LINES.items() if valid_entry(line)),
        key=lambda k: (-score(k), 0 if k == "sign" else 1, k),
    )
    return ranked[0]


def valid_entry(line):
    """Mirror the sealed scorer's gate: UTF-8 text of 1 to 240
    characters, a single line, not only white space."""
    if not isinstance(line, str):
        return False
    if not 1 <= len(line) <= 240:
        return False
    if not line.strip():
        return False
    if "\n" in line or "\r" in line:
        return False
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def get_entry():
    """Return the entry line, verified against the scoring table and the gate."""
    key = pick()
    line = LINES[key]
    assert line == ENTRY, f"scoring drift: table picks {line!r}, expected {ENTRY!r}"
    assert valid_entry(line), f"entry fails the gate: {line!r}"
    # The gate counts characters, not bytes: 123 here, 117 to spare.
    assert len(line) == 123, f"entry length drift: {len(line)} chars"
    return line


def main():
    line = get_entry()
    print(line)
    # The bounty scores /output/entry.txt, so write the same line there too
    # (MAKEFUN_OUTPUT_DIR names that directory when the grader sets it).
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass  # printing the line above is the entry when run outside the grader


if __name__ == "__main__":
    main()
