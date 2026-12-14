"""Write one original one-liner about daily life with an AI assistant."""

import os

LINE = (
    "My AI assistant never judges my 2 a.m. snacks; it just files them "
    "under 'recurring late-night workflow' in my morning briefing."
)


def main() -> None:
    # The gate accepts 1 to 140 characters of UTF-8 text; this line is 127.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError("entry line must be 1 to 140 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
