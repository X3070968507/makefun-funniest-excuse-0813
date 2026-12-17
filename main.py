"""Write one funny excuse for being late to work (max 140 characters)."""

import unicodedata

ENTRY = "Sorry I'm late — I followed a man who looked confident, and now I know where he works but not where I do."

MAX_CHARS = 140
# Words that would make the line read as a real emergency or an insult
# rather than a harmless, boss-safe joke; the entry must avoid all of them.
BANNED_WORDS = frozenset(
    {"dead", "died", "hospital", "police", "stupid", "hate", "quit", "fired"}
)


def _words(entry):
    """Lower-cased alphabetic words, punctuation stripped, in order."""
    cleaned = "".join(ch if ch.isalpha() or ch.isspace() else " " for ch in entry)
    return cleaned.lower().split()


def check_characters(entry):
    """Reject control/format characters and look-alike whitespace.

    A judged one-liner must render identically everywhere: no tabs, no
    zero-width joiners, no non-breaking spaces that could push a copied
    line over the limit or split it across lines in some renderer.
    """
    for ch in entry:
        category = unicodedata.category(ch)
        assert category[0] != "C", f"control/format character U+{ord(ch):04X}"
        assert ch == " " or not ch.isspace(), f"non-plain whitespace U+{ord(ch):04X}"
    # NFC keeps the em dash and apostrophe in their shortest stable form,
    # so the character count a judge measures matches ours exactly.
    assert unicodedata.normalize("NFC", entry) == entry, "not NFC-normalised"


def check_tone(entry):
    """The excuse stays apologetic, harmless and self-deprecating."""
    words = _words(entry)
    assert words[:3] == ["sorry", "i", "m"] or words[:2] == ["sorry", "i"], words[:3]
    assert not (set(words) & BANNED_WORDS), set(words) & BANNED_WORDS
    # Blame lands on the speaker ("I followed ..."), never on the boss.
    assert "you" not in words and "your" not in words
    assert words.count("i") >= 2, "punchline should stay first-person"


def check_structure(entry):
    """One setup, one turn, one punchline -- in a single sentence.

    The joke works because the confident stranger is introduced before
    the reversal; guard that order so a future tweak cannot silently
    flatten it into a plain apology with no twist.
    """
    assert entry.count(".") == 1 and entry.count("—") == 1, entry
    apology, _, rest = entry.partition("—")
    assert "late" in apology, apology
    setup, _, punchline = rest.partition(", and ")
    assert "followed" in setup, setup
    assert "confident" in setup, "setup must plant the confident stranger"
    assert "now I know" in punchline, "punchline must land the reversal"
    assert punchline.strip().endswith("not where I do."), punchline
    # No repeated content word dulls the line; function words may repeat.
    content = [w for w in _words(entry) if len(w) > 3]
    assert len(content) == len(set(content)) + content.count("where") - 1, content
    # Reading time: short enough to say in one breath to a waiting boss.
    assert 12 <= len(entry.split()) <= 24, len(entry.split())


def check_regressions():
    """Validators must actually reject the failure modes they claim to.

    Each case below is a plausible editing accident; if any of them ever
    passes, the self-check has stopped protecting the entry.
    """
    bad_lines = [
        "Sorry I'm late.\nI followed a confident man home instead.",  # two lines
        "Sorry I'm late — " + "very " * 40 + "confused today.",  # over limit
        "Sorry I'm late — your meeting moved, so I blame you entirely.",  # blames boss
        "Sorry I'm late — I was in hospital and the police kept me.",  # not harmless
        "Sorry I'm late\t— I followed a confident man to his office.",  # tab
        "I followed a confident man and now I know where he works.",  # no apology
    ]
    for bad in bad_lines:
        try:
            self_check(bad)
        except AssertionError:
            continue
        raise AssertionError(f"validator accepted a bad line: {bad!r}")


def self_check(entry):
    assert 1 <= len(entry) <= MAX_CHARS, len(entry)
    assert "\n" not in entry and entry == entry.strip()
    assert entry.endswith(".") and "  " not in entry
    assert entry.startswith("Sorry") and len(entry.split()) <= 24
    check_characters(entry)
    check_tone(entry)
    if entry == ENTRY:
        check_structure(entry)


def main():
    self_check(ENTRY)
    check_regressions()
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
