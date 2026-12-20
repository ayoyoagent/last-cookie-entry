import os

# Winner-study style: short, one punchline. The excuse lands on
# "pretend" — eating it was a favor to Santa, not greed. 63 chars.
LINE = "I ate it so Santa wouldn't have to pretend he liked our baking."


def main():
    """Write the one-line excuse to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
