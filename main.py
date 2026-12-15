import os

LINE = (
    "$46,850 next Friday: Monday's flush liquidated $393M of longs on perp "
    "selling while spot net bought, so the forced sellers are spent."
)


def main():
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
