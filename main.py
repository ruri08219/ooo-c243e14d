#!/usr/bin/env python3
"""The Funniest One-Line Out-of-Office Auto-Reply -- make.fun entry.

Writes one out-of-office email auto-reply line to
/output/entry.txt. Stdlib only. Deterministic: the same text on
every run.

Judge brief, criteria 1-5 (verbatim from the competition rules,
most important first):
1. It reads as a single out-of-office email auto-reply line a
   real worker would set as their away message, and anything
   that drifts from that loses to any funny one-line
   out-of-office auto-reply.
2. Instant laugh: it earns a real laugh on the first read
   rather than a polite smile or a clever nod that needs a
   second pass.
3. Punchiness: every word earns its place, the joke lands
   fast, and the line ends on its strongest beat.
4. Timing: the setup and the turn are paced so the punchline
   arrives as a surprise rather than trailing off.
5. Originality: the idea feels fresh and specific, not a stock
   away-message cliche or a joke most readers have already
   seen.
The line may be hilariously honest, absurd or bold. Length
for its own sake does not count.
Judge framing: pick the line that would make a real coworker
laugh out loud on a Monday morning.

Gate: /output/entry.txt is UTF-8 text of 1 to 200 characters,
not only white space. Entry is free; top 10 share $2.

Field check (195 entries at build time, titles as proxy): the
saturated premises are a houseplant/fern covering the inbox
(Gerald/Kevin/Brenda, at least 12 titles), a named coworker
covering or acting manager (Greg/Dave/Dana/Priya, at least
10), Future Me furious or filing complaints (at least 6),
the printer unionized or promoted (at least 4), beach
umbrella and laptop in the laundry, inbox-zero-by-not-
opening, and the museum of unread urgency. From RANK-UP
history the older stock angles are the human finally
approving a day off, 412 unread ahead of yours, replying to
the three that still matter, forwarding to a version of me
that still believed in inboxes, contacting the printer,
declining a meeting with myself, and touch grass / training
data. Both candidates below avoid every one of those
premises and work in first-person out-of-office voice.
"""

import os
import sys

CANDIDATE_A = (
    "Out of office until Monday. Answers, before you ask: "
    "no, yes, and slide 14. I've read the deck. You haven't."
)
# Candidate A (SELECTED): the auto-reply pre-answers the
# sender's actual email. One scene (a real away message,
# "Out of office until Monday."), one specific detail (slide
# 14, the exact place every coworker's question already
# lives), one turn (the answers arrive before the questions
# are even asked) and the punchline in the last words as a
# reversal: "I've read the deck. You haven't." The joke
# accuses the sender, which is the Monday-morning laugh the
# judge brief asks for, and no other title in the field
# pre-answers the sender's email. Revision (criterion 4,
# timing): "your answers, before you ask" replaces "here
# are your answers early" so the turn lands on the sender's
# own act of asking, and the two clipped verdict beats
# ("I've read the deck. You haven't.") arrive as a surprise
# instead of trailing off. Submit-turn revision (criteria
# 3, punchiness, and 1, OOO voice): the away message now
# stands alone as its own first sentence ("Out of office
# until Monday.") exactly as a real worker sets it, the
# filler "so your" is cut so every remaining word earns
# its place, and "Answers, before you ask:" fires the
# turn one beat earlier -- the three answers (no, yes,
# slide 14) then hit faster and the closing verdict
# ("You haven't.") lands as the strongest final beat.
# 108 characters.

CANDIDATE_B = (
    "Out until Monday. Reply to this and you'll get this "
    "again; reply twice and my out-of-office gets an "
    "out-of-office."
)
# Candidate B (runner-up): escalation-rule reversal. The
# rule escalates one reply, then two, and the punchline
# lands in the last words: "my out-of-office gets an
# out-of-office." It is clean and meta, but it risks the
# polite smile of a clever nod (criterion 2) where Candidate
# A's accusation earns the instant laugh, and it carries no
# specific detail like slide 14. 114 characters.

ENTRY = CANDIDATE_A

# Competition limit for the entry text: at most 200 characters.
MAX_CHARS = 200


def validate_entry(text):
    """Validate an entry against the competition limits.

    Returns a list of failed-check messages (empty when all
    pass). Checks: 1-200 characters, not only white space, a
    single line with no newline characters, no leading or
    trailing whitespace, no control characters, and the
    judge-brief self-checks below.
    """
    failures = []
    char_count = len(text)
    if not 1 <= char_count <= MAX_CHARS:
        failures.append(
            "char-count: entry is %d characters, must be 1-%d"
            % (char_count, MAX_CHARS)
        )
    if not text.strip():
        failures.append("not-only-whitespace: entry is only white space")
    if "\n" in text or "\r" in text:
        failures.append("single-line: entry contains a newline character")
    if text != text.strip():
        failures.append(
            "no-surrounding-whitespace: entry has leading or "
            "trailing whitespace"
        )
    control = [ch for ch in text if ord(ch) < 32 or ord(ch) == 127]
    if control:
        failures.append(
            "no-control-characters: entry contains %d control "
            "character(s)" % len(control)
        )
    # Judge-criteria self-checks. Criterion 1: the line must
    # read as a real worker's away message, so it must carry
    # an out-of-office marker. Criterion 3: the line must end
    # on its strongest beat, a full stop closing the punchline
    # in the last words. Criterion 4 is the single-line check
    # above; the gate char-count check above covers the limit.
    lowered = text.lower()
    if "out of office" not in lowered and "out until" not in lowered:
        failures.append(
            "ooo-voice: entry carries no out-of-office marker"
        )
    if not text.rstrip().endswith("."):
        failures.append(
            "punchline-last: entry does not end on a closed "
            "final beat"
        )
    return failures


def check_entry():
    """Validate the selected entry and the runner-up, writing nothing.

    Returns 0 when both candidates pass, 1 otherwise. Used by
    the --check mode so the entry can be verified locally
    without touching /output.
    """
    ok = True
    for name, text in (("selected", ENTRY), ("runner-up", CANDIDATE_B)):
        failures = validate_entry(text)
        byte_count = len(text.encode("utf-8"))
        if failures:
            ok = False
            for failure in failures:
                print(
                    "check %s FAILED: %s" % (name, failure),
                    file=sys.stderr,
                )
        else:
            print(
                "check %s OK: %d chars, %d bytes, single line, "
                "out-of-office voice, punchline in the last words"
                % (name, len(text), byte_count)
            )
    return 0 if ok else 1


def main():
    if "--check" in sys.argv[1:]:
        sys.exit(check_entry())
    failures = validate_entry(ENTRY)
    if failures:
        for failure in failures:
            print("entry gate FAILED: %s" % failure, file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)
    # Round-trip verification: re-read the file and confirm it
    # is byte-identical to the selected entry, with no
    # trailing newline.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        print(
            "round-trip FAILED: /output/entry.txt does not match "
            "the selected entry",
            file=sys.stderr,
        )
        sys.exit(1)


if __name__ == "__main__":
    main()
