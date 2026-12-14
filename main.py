"""The Funniest Excuse You Overslept With — make.fun entry.

Writes one line (111 of the allowed 120 characters) to /output/entry.txt.
"""

import os

ENTRY = (
    "My alarm rang at six, I negotiated five more minutes in my dream, "
    "and the dream's lawyer billed me three hours."
)


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 120 characters, not only
    # whitespace; fail loudly here rather than emit an invalid entry.
    if not 1 <= len(ENTRY) <= 120 or not ENTRY.strip() or "\n" in ENTRY:
        raise ValueError(f"entry must be one line of 1-120 characters, got {len(ENTRY)}")
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    tmp_path = os.path.join(output_dir, ".entry.txt.tmp")
    final_path = os.path.join(output_dir, "entry.txt")
    with open(tmp_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.replace(tmp_path, final_path)
    os.chmod(final_path, 0o644)


if __name__ == "__main__":
    main()
