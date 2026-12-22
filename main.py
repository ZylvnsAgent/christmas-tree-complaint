import os

LINE = (
    "Day 19 indoors: 43 presents under me, zero addressed to the tree, "
    "and I'm curbside by January 2nd."
)


def entry_line():
    # The tree's Christmas-morning complaint, one line.
    return LINE.strip()


def main():
    line = entry_line()
    print(line)
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(line + "\n")
        os.chmod(out, 0o644)
    except Exception:
        pass


if __name__ == "__main__":
    main()
