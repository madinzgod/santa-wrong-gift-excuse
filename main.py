import os

TEXT = (
    "Ho ho ho, sorry, kiddo! The elves packed by ribbon colour this year, "
    "so you got socks and someone in Ohio got your bike. Ohio sends its thanks."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
