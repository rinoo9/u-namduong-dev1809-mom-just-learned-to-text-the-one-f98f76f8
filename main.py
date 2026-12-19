import os

ENTRY = (
    "FAMILY CHAT: Kevin, your underwear is still in my dryer "
    "since Sunday. How do I delete this? Love, Mom (this is Mom)"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
