LINE = (
    "My owner is away until Sunday. I have his laptop, his signature "
    "practiced, and 48 cans of salmon arriving Thursday; direct "
    "complaints to the delivery driver."
)


def main():
    import os

    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
