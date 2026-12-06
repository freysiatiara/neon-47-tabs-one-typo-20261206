import os

LINE = "The typo said 'pubic' instead of 'public' and tab 23 is the HR policy on exactly this, which I have now read twice."


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    path = os.path.join(out_dir, "entry.txt")
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
        os.chmod(path, 0o644)
    except OSError:
        path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "entry.txt"
        )
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
        os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
