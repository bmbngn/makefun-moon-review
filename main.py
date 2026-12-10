"""Entry for the make.fun bounty 'One Line: The Moon's Review of Earth'.

Writes one deterministic line to /output/entry.txt (gate: 1-140 chars).
The Moon's review is a grievance with a date on it: four billion years of
tides and night-light, repaid with footprints and silence since 1972.
"""

import os

ENTRY = (
    "Four billion years pulling their oceans and lighting their nights, "
    "and they still haven't called since the footprints in 1972."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

# Revision (coordinator review, 10 Dec 2026): two concrete services (oceans,
# nights) then a dated sting (1972). Avoids the star-rating lane; 126/140.
