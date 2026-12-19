import os

LINE = (
    "Sorry, I joined the wrong meeting so confidently "
    "they let me present for twenty minutes."
)


def main():
    assert len(LINE) <= 150 and len(LINE.split()) <= 20
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    folder = os.path.dirname(out)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
