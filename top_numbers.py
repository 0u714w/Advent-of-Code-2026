import sys
from pathlib import Path


def parse_numbers(raw_input: str) -> list[float]:
    """Parse comma-, whitespace-, or semicolon-separated numbers."""
    normalized = raw_input.replace(";", " ").replace(",", " ")
    return [float(value) for value in normalized.split()]


def format_number(value: float) -> str:
    """Format whole numbers without a decimal suffix."""
    return str(int(value)) if value.is_integer() else str(value)


def main() -> None:
    input_path = Path(sys.argv[1] if len(sys.argv) > 1 else "aoc_input.txt")

    if not input_path.exists():
        print(f"Input file not found: {input_path}")
        return

    raw_input = input_path.read_text(encoding="utf-8").strip()
    if not raw_input:
        print("No numbers entered.")
        return

    try:
        numbers = parse_numbers(raw_input)
    except ValueError:
        print("Please enter only valid numbers.")
        return

    counts: dict[float, int] = {}
    for number in numbers:
        counts[number] = counts.get(number, 0) + 1

    least_common_numbers = sorted(counts.items(), key=lambda item: (item[1], item[0]))[:3]

    print("Top three least common numbers:")
    for number, count in least_common_numbers:
        noun = "time" if count == 1 else "times"
        print(f"{format_number(number)}: {count} {noun}")


if __name__ == "__main__":
    main()
