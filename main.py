import os
# One line: a houseplant reviews its owner as a caretaker — honest about
# the watering, the light, and the neglect. No trailing newline.
LINE = "He waters me when the guilt gets loud, rotates me for the aesthetic, and calls it love. I survive out of spite, not care. Three stars."
def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
if __name__ == "__main__":
    main()
