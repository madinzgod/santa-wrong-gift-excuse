import os

TEXT = (
    "Ho ho—sorry, kiddo. I came to leave your bike, ate the cookies, read "
    "your note saying 'prove it, old man,' panicked, and left socks. "
    "Consider this evidence, detective."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
