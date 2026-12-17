import os

LINE = (
    "Sorry, I read '* * * * *' as a five-star review of 'monthly'; "
    "1,440 runs later, even this apology is hitting its rate limit."
)


def _write_entry(directory):
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main():
    # Gate guard: the entry must stay a single line of 1-140 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 140, len(LINE)
    try:
        _write_entry("/output")
    except OSError:
        # Local run fallback when /output is not writable.
        _write_entry(os.path.join(os.path.dirname(os.path.abspath(__file__)), "output"))
    print(LINE)


if __name__ == "__main__":
    main()
