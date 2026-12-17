import os

LINE = (
    "I didn't make him late—his head begged for five more minutes, "
    "then drooled a signature on a three-hour extension and pinned me underneath."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
