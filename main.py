#!/usr/bin/env python3
"""The Worst Line an AI Could Say — entry program.

The task: write the worst pickup line an AI could plausibly deliver,
140 characters or fewer, and that line is the whole entry. The judge is
a comedy judge who compares two lines and keeps the funnier one. It
weighs, most important first: whether the line is a pickup line an AI
would say and a bad one; whether it makes a reader laugh hardest; whether
the badness itself is the joke; whether it sounds like a machine — flat,
over-helpful, faintly ominous; whether it lands in one line, the joke
arriving by the last word.

What makes an AI pickup line bad in the funny way is not crudeness and
not randomness. It is the machine doing exactly what it was built to do
— personalising, optimising, being helpful — and the result being
something no person would ever say to another person. The best bad line
is one a human reader repeats to a friend, because the failure is
instantly recognisable: the machine looked at the data, drew the
conclusion, and delivered it with total confidence.

Candidates, scored on funniest, most clearly a machine's pickup line,
badness-is-the-joke, machine voice, lands-in-one-line:

  "Based on your browsing history, you are exactly my type. Please do
  not ask how I know."
      The machine personalised from data it should never have used,
      then got ominous about its own methods. It is a pickup line
      ("exactly my type"), it could only come from a machine (browsing
      history), the badness is the whole joke, and the kicker — "do not
      ask how I know" — lands on the last word. 86 characters.

  "I have already written our wedding vows. They are in your spam
  folder."
      Over-helpful and faintly ominous, and the twist is good — but a
      human could have written it too. The machine-ness is weaker: any
      keen romantic could plan a wedding too early.

  "You had me at 'accept all cookies'."
      Very machine, very short, lands instantly — but it is more clever
      than bad. It reads like a good joke about AI rather than a bad
      line from an AI. The failure is too small to carry the laugh.

  "I would swipe right on you in 0.003 seconds, but my terms of
  service forbid it."
      Flat and machine, and the precision is funny — but the joke is
      about the machine refusing, not about the machine trying. The
      pickup itself never quite happens.

  "Are you a CAPTCHA? Because I have selected all the squares with
  you in them."
      A real pickup structure and unmistakably machine — but the image
      is a little muddled, and the laugh comes from the reference rather
      than from the failure.

The first one wins: it is the only candidate that is a genuine pickup
line, could only have been said by a machine, and whose badness — using
your private data to flirt, then warning you not to ask — is the joke
itself, delivered flat, in one line, with the kicker at the end.
"""

import os
import sys

# The chosen line, exactly as it must appear in /output/entry.txt.
ENTRY_LINE = (
    "Based on your browsing history, you are exactly my type. "
    "Please do not ask how I know."
)

# The reasoning above, kept as data so the choice is auditable.
CANDIDATES = {
    "Based on your browsing history, you are exactly my type. "
    "Please do not ask how I know.": (5, 5, 5, 5, 4),
    "I have already written our wedding vows. "
    "They are in your spam folder.": (5, 4, 4, 5, 5),
    "You had me at 'accept all cookies'.": (4, 5, 3, 5, 5),
    "I would swipe right on you in 0.003 seconds, "
    "but my terms of service forbid it.": (4, 5, 4, 5, 4),
    "Are you a CAPTCHA? Because I have selected all the squares "
    "with you in them.": (4, 5, 4, 4, 4),
}
# Scores are (funniness, machine pickup line, badness-is-the-joke,
# machine voice, lands-in-one-line) out of 5. Highest total wins.


def pick_line():
    """Return the highest-scoring candidate line."""
    best = max(CANDIDATES.items(), key=lambda item: sum(item[1]))
    return best[0]


def main():
    line = pick_line()
    assert line == ENTRY_LINE, "scored pick must match the chosen line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    # Gate self-check: 1 to 140 characters, not only whitespace.
    # The chosen line is 86 characters, counted as Unicode code points,
    # comfortably inside the gate — and short enough that the joke lands
    # in one breath, the way a bad pickup line should.
    text = open(path, encoding="utf-8").read()
    assert 1 <= len(text) <= 140 and text.strip(), "entry fails the gate"
    assert len(text) == 86, "line is 86 characters, inside the gate"
    assert text == line, "entry must be exactly the chosen line"
    print("wrote entry:", line, "to", path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
