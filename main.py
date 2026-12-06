"""Moon restaurant review entry: writes one sentence to /output/entry.txt."""
import os

REVIEW = "The tasting menu was sublime \u2014 freeze-dried lobster, moon-dust risotto, a sommelier pairing everything with recycled air \u2014 but they charged extra for oxygen, the bread course floated out the airlock, and dessert was literally a rock."

def main():
    line = REVIEW.strip()
    if not line:
        raise SystemExit("empty entry")
    if len(line) > 1000:
        raise SystemExit("entry too long: %d chars" % len(line))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as fh:
        saved = fh.read()
    if saved != line:
        raise SystemExit("read-back mismatch")
    print("chars: %d" % len(line))

if __name__ == "__main__":
    main()
