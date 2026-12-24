import os

TEXT = (
    "Ho ho—sorry, kiddo: your bike is under the tree next door, because "
    "their dog has been very good and, frankly, has better handwriting."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
