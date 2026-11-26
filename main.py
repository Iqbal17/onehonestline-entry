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


def main():
    validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
