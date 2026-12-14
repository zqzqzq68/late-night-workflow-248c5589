"""Write one original one-liner about daily life with an AI assistant."""

import os

LINE = (
    "My AI assistant never judges my 2 a.m. snacks; it just files them "
    "under 'recurring late-night workflow' in my morning briefing."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
