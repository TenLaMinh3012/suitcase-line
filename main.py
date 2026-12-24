"""One line from a suitcase after the trip."""
import os

TEXT = (
    "You packed three outfits for two days, wore the same hoodie the whole "
    "trip, and brought me home full of sand and exactly one (1) souvenir spoon."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 180, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
