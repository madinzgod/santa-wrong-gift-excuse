import os

TEXT = (
    "Ho ho ho, sorry, kiddo: Rudolph's nose died, we navigated by Christmas "
    "lights, and your bike is now parked at the house with better decorations."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
