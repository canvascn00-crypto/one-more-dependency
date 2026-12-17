"""Write the one-line dependency excuse to /output/entry.txt."""

import os

TEXT = (
    "Just one more: it only adds 312 transitive packages, but one of "
    "them knows a guy who can left-pad a string from 2016."
)
MAX_CHARS = 200


def main() -> None:
    assert "\n" not in TEXT
    assert TEXT == TEXT.strip() and TEXT.isascii()
    assert 1 <= len(TEXT) <= MAX_CHARS
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
