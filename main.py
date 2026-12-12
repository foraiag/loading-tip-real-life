"""Loading-screen tip for surviving everyday adult life."""

TIP = (
    "Tip: If adult life is stuck at 99%, check laundry "
    "— it respawned while you were answering emails about rent."
)


def write_tip(path):
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TIP + "\n")


def main():
    # Gate: 1-160 characters; brief: one sentence, at most 25 words.
    assert 1 <= len(TIP) <= 160, len(TIP)
    assert len(TIP.split()) <= 25, len(TIP.split())
    try:
        write_tip("/output/entry.txt")
    except OSError:
        import os

        os.makedirs("output", exist_ok=True)
        write_tip("output/entry.txt")
    print(TIP)


if __name__ == "__main__":
    main()
