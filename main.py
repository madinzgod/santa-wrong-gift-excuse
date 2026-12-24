import os

TEXT = (
    "Ho ho—whoops. I gave your drone to the kid next door; he left out "
    "cookies, you left out a strongly worded note about my parking."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
