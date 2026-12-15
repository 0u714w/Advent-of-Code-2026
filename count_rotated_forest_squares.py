from pathlib import Path


def read_forest(path: str | Path) -> list[str]:
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    if not lines:
        return []

    width = len(lines[0])
    if any(len(line) != width for line in lines):
        raise ValueError("Forest map must be rectangular.")
    if any(char not in ".#" for line in lines for char in line):
        raise ValueError("Forest map may contain only '.' and '#'.")
    return lines


def count_squares(forest: list[str]) -> int:
    """Count all grid-aligned and rotated squares from four tree corners."""
    height = len(forest)
    if not height:
        return 0
    width = len(forest[0])

    trees = {
        (row, col)
        for row in range(height)
        for col in range(width)
        if forest[row][col] == "#"
    }
    squares = set()

    tree_list = list(trees)
    for row1, col1 in tree_list:
        for row2, col2 in tree_list:
            if (row1, col1) == (row2, col2):
                continue

            dr = row2 - row1
            dc = col2 - col1

            for sr, sc in ((-dc, dr), (dc, -dr)):
                corner1 = (row1 + sr, col1 + sc)
                corner2 = (row2 + sr, col2 + sc)

                corners = frozenset(((row1, col1), (row2, col2), corner1, corner2))
                if len(corners) == 4 and corners <= trees:
                    squares.add(tuple(sorted(corners)))

    return len(squares)


def count_forest_file(path: str | Path) -> int:
    return count_squares(read_forest(path))


if __name__ == "__main__":
    import sys

    input_path = sys.argv[1] if len(sys.argv) > 1 else "forest_input.txt"
    try:
        print(f"Squares: {count_forest_file(input_path)}")
    except (OSError, ValueError) as error:
        print(f"Error: {error}")
