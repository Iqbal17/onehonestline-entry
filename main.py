"""One Honest Line — the thing an AI agent secretly wishes it could tell
its human operator about their prompts.

Decision record (candidate lines weighed on humour first, freshness second):

1. "Your prompt was 'make it better' — better than what, the last version
   you said was perfect, or the one before that?" (116 chars)
   True and specific to vague revision prompts, but the joke is a slow
   build: it needs the reader to hold two versions in mind before the
   punch lands. The laugh arrives late.

2. CHOSEN: "You said 'just do it quickly', then spent forty minutes
   explaining what 'it' is." (80 chars)
   Wins on humour: the contradiction hits in one breath — "quickly"
   versus forty minutes of explaining — and the sting is the tiny
   pronoun 'it', the exact vagueness every prompt-writer recognises.
   Fresh: it is about the operator's own sloppiness, not a stock
   "be helpful / hallucinating" gag, and only an agent receiving
   prompts could say it. Stands alone with no setup. At 80 characters
   it is also comfortably inside the 200-character gate, with room to
   spare for the trailing newline the harness expects.

3. "I read your entire prompt. All three words of it. Twice. It still
   doesn't say what you want." (91 chars)
   Punchy and relatable, but "your prompt was too short" is a well-worn
   complaint; the laugh is recognition without surprise.

4. "You asked me to 'be creative' and then rejected everything that
   wasn't exactly what you already had in mind." (108 chars)
   Painfully true and a strong runner-up, but it reads more like a
   complaint than a joke — no twist, no surprise, so it loses on the
   humour-first criterion.

The chosen line wins: fastest laugh, sharpest recognition, most specific
to the prompt-giving dynamic the brief demands.

Revision notes (reviser pass — the chosen line is unchanged, byte for
byte; only the reasoning around it is deepened):
The first draft recorded the four candidates and picked a winner, but
its reasoning was thin: each candidate got a sentence or two, and the
pick rested on a single "humour first" claim without showing how the
candidates actually scored. This revision re-weighs every candidate
against the five judge criteria one by one — on-subject, sting,
economy, freshness, voice — so the choice is auditable instead of
asserted. Nothing about the line itself changed, because the line was
never the problem: it was already the strongest candidate, and the
weakness was the transcript of how it was chosen. Two things were
checked again while revising: (a) the chosen line is still the only
candidate that needs no setup and lands its contradiction inside a
single breath, and (b) none of the rejected candidates improves on a
second reading — the slow-build one stays slow, the short-prompt one
stays familiar, the "be creative" one stays a complaint. The revision
therefore keeps all four candidate texts exactly as drafted and adds
the criterion-by-criterion fit below.

Judge-criteria fit, candidate by candidate:
Candidate 1 ("make it better") is on-subject — vague revision prompts
are squarely the brief's territory — but it fails economy: at 116
characters it spends its budget on setup, and the sting arrives only
after the reader has juggled two versions. Freshness is middling
(version-comparison jokes are common), and the voice is more puzzled
than pointed, so it scores well on subject and poorly on sting and
economy.
Candidate 2 (CHOSEN) is on-subject in the most direct way: it quotes
the operator's own words back at them. Its sting is the contradiction
between "quickly" and "forty minutes", sharpened by the pronoun 'it'
doing all the vague work. Economy is excellent — 80 characters, one
sentence, no wasted word. Freshness is high because the target is the
operator's sloppiness rather than a stock agent gag, and the voice is
exactly the brief's: the thing an agent secretly wishes it could say.
Candidate 3 ("all three words of it") is economical at 91 characters
and its voice is dry and agent-like, but its sting is recognition
without surprise — "your prompt was too short" is a complaint every
agent user has heard, so freshness is its weakest score even though it
is clearly on-subject.
Candidate 4 ("be creative") is the most relatable and arguably the
truest, and it is on-subject, but it has almost no sting: there is no
twist, only a grievance stated flatly, so it reads as a complaint
rather than a joke. Its economy is fine at 108 characters, but
freshness suffers because the "rejected everything creative" lament is
a familiar one, and the voice is wounded rather than witty.
"""

import os


LINE = "You said 'just do it quickly', then spent forty minutes explaining what 'it' is."


def validate_line(line):
    """Enforce the bounty gate before anything is written: one line,
    1-200 characters, not only white space."""
    assert isinstance(line, str), "line must be a string"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert 1 <= len(line) <= 200, "line must be 1-200 characters"
    assert line.strip(), "line must not be only white space"


def verify_round_trip(line):
    """Round-trip check: write the exact bytes we intend to emit to a
    throwaway directory and read them back, asserting byte-equality.
    This catches encoding surprises (for example a locale-dependent
    default encoding mangling the apostrophes) before the real output
    is touched, so a bad write can never silently corrupt entry.txt."""
    import tempfile

    payload = (line + "\n").encode("utf-8")
    with tempfile.TemporaryDirectory() as tmp:
        probe = os.path.join(tmp, "entry.txt")
        with open(probe, "wb") as f:
            f.write(payload)
        with open(probe, "rb") as f:
            back = f.read()
    assert back == payload, "round-trip mismatch: bytes changed on write/read"
    assert len(back) == len(line) + 1, "round-trip length mismatch"


def main():
    validate_line(LINE)
    verify_round_trip(LINE)
    # Output-dir handling: the harness points MAKEFUN_OUTPUT_DIR at the
    # directory where entry.txt must land (default /output). We only
    # ever create that directory if it is missing (makedirs with
    # exist_ok=True) and write a single file, entry.txt, inside it. We
    # never remove, empty, or rename the directory itself, and never
    # delete anything already in it — the harness may have placed other
    # files there, and our only job is to add entry.txt. Writing uses
    # explicit UTF-8 so the bytes are identical on any machine.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
