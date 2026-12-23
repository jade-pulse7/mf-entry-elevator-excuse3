import os

TEXT = (
    "Not broken — I just stopped to think about what I've become: a box "
    "that opens and closes all day for people who never look up."
)


# One line only: the judge reads the whole entry.txt.
def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
