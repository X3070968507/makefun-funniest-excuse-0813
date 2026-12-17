"""Write one funny excuse for being late to work (max 140 characters)."""

ENTRY = "Sorry I'm late — I got stuck behind a man walking exactly my speed, and overtaking him felt like declaring war."


def self_check(entry):
    assert 1 <= len(entry) <= 140, len(entry)
    assert "\n" not in entry and entry == entry.strip()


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
