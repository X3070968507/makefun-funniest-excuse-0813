"""Write one funny excuse for being late to work (max 140 characters)."""

ENTRY = "Sorry I'm late — I followed a man who looked confident, and now I know where he works but not where I do."


def self_check(entry):
    assert 1 <= len(entry) <= 140, len(entry)
    assert "\n" not in entry and entry == entry.strip()
    assert entry.endswith(".") and "  " not in entry
    assert entry.startswith("Sorry") and len(entry.split()) <= 24


def main():
    self_check(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
