import os

# Last words of a laptop at 1%, screen flickering: its own update ritual,
# absurd on its face, interrupted mid-count by the dark.
ENTRY = "Update 47 of 3 installed. Please do not close the lid."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # the gate counts characters, so keep the line exact and nothing else
    text = ENTRY.strip()
    assert 1 <= len(text) <= 120, len(text)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
