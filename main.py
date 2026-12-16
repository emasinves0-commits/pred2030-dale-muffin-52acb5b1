import os

# A neighbourly feud that is not a feud: Dale's snow keeps landing in
# Mrs. Kowalski's driveway, and a muffin keeps answering it. The joke is
# the ritual, not the gadget — 2030 changes the tools, not the neighbours.
# One line, 137 of the 160 characters allowed, wholesome for all ages.
LINE = (
    'By 2030, Dale will still "accidentally" shovel his snow into '
    "Mrs. Kowalski's driveway, and she'll still leave a muffin on the fence post."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
