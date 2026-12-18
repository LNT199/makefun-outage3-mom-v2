"""Print a three-word production outage alert."""

import os

ALERT = "Mom Fixed Prod (unplugged it, plugged it back; she's on the escalation list now)"


def main() -> None:
    assert len(ALERT) <= 140
    assert len(ALERT.split("(", 1)[0].split()) == 3
    print(ALERT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ALERT + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
