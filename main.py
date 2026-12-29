"""One-sentence excuse, spoken by the keys themselves.

Why it works:
- Voice: the keys speak in first-person plural ("we"), sounding mildly
  offended rather than guilty, which flips who is to blame.
- Concrete detail: the hook by the door, the double pocket-pat treated
  as a real check, and the groceries are recognizable leaving rituals.
- Punchline timing: the excuse builds through your actions first, then
  lands on the short reversal at the very end -- staying home.
- Fresh angle: instead of claiming they hid or ran away, the keys argue
  they never moved at all, so the lockout was really an abandonment.
"""

import os

SENTENCE = (
    "We hung on the hook by the door in plain sight, but you patted your "
    "pocket twice like that counted as checking, grabbed the groceries, "
    "and left, so we did not lock you out, we stayed home."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 200, len(SENTENCE)
    assert "\n" not in SENTENCE
    assert SENTENCE.endswith(".")
    assert SENTENCE.count(".") == 1
    assert SENTENCE.strip()

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
