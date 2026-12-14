"""A one-liner about daily life with an AI assistant, humor first.

Craft notes. The brief wants a recognisable assistant moment, an
unexpected turn that lands in one reading, and a fresh angle -- not the
generic robot-takeover joke every field already contains. Drafts cut:

- "My assistant remembers everything except that I said 'short answer'."
  True, but it states the gripe instead of staging it.
- "It says 'Great question!' so often I grade my own questions now."
  The sycophancy angle is good; the grading tail is one beat too clever.
- "I told it to be honest, then argued with the honesty for ten minutes."
  A real moment, yet it could be about any blunt friend, not an assistant.
- "It apologised for the confusion, then diagrammed the confusion."
  Funny image, but apology jokes are the most crowded shelf in this genre.
- "My assistant finished my sentence, my email, and my grocery list."
  Neat triple, no twist -- it ends where the reader already expects.
- "I asked for a one-sentence answer; my assistant sent headings,
  bullets, and a conclusion." Winner: anyone who uses an assistant has
  lived this exact betrayal, the three concrete nouns escalate in
  deadpan order, and "a conclusion" is the last-word punch -- a whole
  report structure delivered where one sentence was begged for.
"""

from pathlib import Path

ENTRY = (
    "I asked for a one-sentence answer; my assistant sent "
    "headings, bullets, and a conclusion."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

# Revision note: re-read the life-with-AI one-liner and kept the phrasing,
# since the assistant's helpfulness is funnier when stated plainly.
