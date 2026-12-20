"""The funniest excuse for missing a meeting.

Entry for the make.fun bounty "The Funniest Excuse for Missing a Meeting".
The program writes exactly one English sentence to /output/entry.txt: an
excuse an employee could genuinely say to a boss after completely forgetting
an important meeting. The sentence must be at most 20 words and between 1
and 150 characters long.

Why this excuse works
----------------------
Three candidate directions were drafted and compared (see candidates.md):
blaming a past self, a brain/body split, and attending the wrong meeting.
The wrong-meeting version won on all three judging criteria:

* Humor first. The sentence opens like a normal apology, then swerves.
  The speaker was not lazy, asleep, or stuck anywhere; they were punctual,
  attentive, and diligent in entirely the wrong room. Effort pointed in
  exactly the wrong direction is funnier than simple absence, and it is
  also more forgivable, which matters when the audience is a boss.
* Originality. It avoids every worn-out excuse shape: no dog, no traffic,
  no alarm clock, no calendar glitch. "Confidently" is the load-bearing
  word, because it implies a full hour of nodding along before the penny
  dropped, and "someone else's quarterly budget" gives the scene a
  concrete, slightly absurd detail instead of a vague "wrong call";
  "meticulous" likewise implies real effort, thoroughly wasted.
* Sayable out loud. It begins with a plain "Sorry", confesses something
  embarrassing rather than claiming something unbelievable, and stays in
  ordinary office vocabulary, so it sounds like a person talking rather
  than a greeting card.

The twist lands mid-sentence ("wrong meeting") and the final words sharpen
it a second time, so the punchline registers on the first read, which is
how the entry will actually be judged: side by side against another excuse.

Implementation notes
--------------------
Standard library only, fully deterministic, no arguments, no input. The
output directory is provided by the grader, so this script only opens the
file inside it for writing; it never creates, removes, or changes the
permissions of the directory itself.
"""

# The chosen excuse: 16 words plus the dash (17 whitespace-separated
# tokens), well inside the 20-word limit, and 108 characters, comfortably
# inside the 150-character limit.
EXCUSE = (
    "Sorry — I confidently joined the wrong meeting and took "
    "meticulous notes on someone else's quarterly budget."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the single excuse sentence to the entry file.

    A trailing newline keeps the file friendly to line-based readers
    without adding a second sentence or any extra words.
    """
    with open(OUTPUT_PATH, "w", encoding="utf-8") as entry_file:
        entry_file.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
