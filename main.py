"""Last Cookie Excuse entry: writes one funny line to /output/entry.txt."""

import os

ENTRY = (
    "Santa gets Christmas cookies at every house; I eat the last one and "
    "face a family tribunal. Where's my union rep?"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
