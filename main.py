# Bitcoin Closing Price on 7 December - one line calling the close.
# Revision: repriced after the rebound - $40,833 flush done, buyers above $43,000.
import os

TEXT = "BTC closes 7 December at $46,800. The flush to $40,833 is done, buyers stepped in above $43,000, and the rebound holds into the close with the Fed decision still ahead."
LIMIT = 240


def entry():
    text = TEXT.strip()
    assert text, "entry must not be empty"
    assert len(text) <= LIMIT, "entry exceeds the character limit"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
