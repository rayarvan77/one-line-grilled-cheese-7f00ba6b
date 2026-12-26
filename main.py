"""Emit the single-sentence grilled cheese recipe for the judges."""

from pathlib import Path

LINE = (
    "Mayo both outsides of two 1cm sourdough slices (1 tsp each), fill "
    "edge-to-edge with 40g grated sharp cheddar plus 20g Gruyère, cook "
    "low under a lid 4 minutes a side, rest 1 minute, then cut."
)


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
