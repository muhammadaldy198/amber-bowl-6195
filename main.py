"""Write the one-line ramen recipe to /output/entry.txt."""

import os

LINE = (
    "Braise 300g belly 90 min in soy, mirin, sake, steep 5g katsuobushi "
    "in 30ml braise as tare, pour 350ml broth over 90-sec noodles, "
    "add torched chashu, 6.5-min egg, scallions: charred edges crackle."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    assert LINE.endswith(".")
    assert LINE.count(".") >= 1
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
