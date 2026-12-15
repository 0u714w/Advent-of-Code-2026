from pathlib import Path
import sys

RAINBOW = "roygbv"

WAYPOINT_TEXT = """bbgorbobbobvbbrgrvrroovoovvgggooovbogboobvoogroorrvbgborgrorroogboobvoboroovrobbovgbovrborooroboorobgoorrbbvoobboogrrvbrgbvoboogbvbvrboroogovrgggrorgbooogboogrrovooovbbogvorbgobgrvggbogbvorvvgbbboborbbgovroogoogoorgoovgbgbvrorrorbovrogrgvrrooogoooggvoovovborgogroboorbbgggrooroorrorbgobrbrgbbogbrbogrrorgrvrroovvbbobgbogoorggborooooogbgvrbobbooovrgrbvrorgovbovbgbvggrogrrbgovvrgbovorvgbgovoooogrobggbrvgrrgrobgorbrvoogrogooboobrrgobbrbgoorvbrogvbgrbbbbgbobgbbgovbvogorbbboobvvvooobrogvgovvboggrrvborobrbrgrrrrgrrggobgbobbggroorogoobrbbrbobbbbggrgorooggrgroorobbrgvrorbbbbovbrgrbroogoobobbboggvobrrobrovgvrbvgroorgbgogovrorbvvbobbbobvggrrborgbrvovvvgvorbobgboobbbbgoorboggrobrbrggvgrbvbgbvvrggobvoororobgbvrgbgbbooooobbooborrogggorovgbbobgbbvrggovogobboobgrrrbbgborbbrvgrbbvvvbgbrvooooororobobvgrovogvrvogoogbvoobrgrovboobrbgovboboboobgbvvoorbogbggbbvrovrgggovrbovogggovbggboobbbgggrobobgobbvoorborbooogvbvvgbgrogrrrbobggvvgoorrvrooobroboroorobgbogrgorbgvbgogogvboooobrrrrogrggrvrbovobogbvoboogovbbrobobbggv"""

VALID_COLORS = set(RAINBOW)


def calculate_distance(program: str, start_color: str = "r") -> int:
    """Return distance using the repeating roygbv waypoint sequence."""
    program = "".join(program.split()).strip().lower()

    if not program:
        raise ValueError("The program is empty.")
    if any(char not in VALID_COLORS for char in program):
        raise ValueError("The program must contain only r, o, y, g, b, i, or v.")
    if start_color not in VALID_COLORS:
        raise ValueError("The starting color must be in roygbv.")

    rainbow_position = RAINBOW.index(start_color)
    total = 0

    for instruction in program:
        target_position = RAINBOW.index(instruction)
        distance = (target_position - rainbow_position) % len(RAINBOW)
        if distance == 0:
            distance = len(RAINBOW)

        rainbow_position = target_position
        total += distance

    return total


def rearrange_program(program: str, start_color: str = "r") -> str:
    """Reorder remaining instructions to maximize each successive distance."""
    program = "".join(program.split()).strip().lower()

    if any(char not in VALID_COLORS for char in program):
        raise ValueError("The program must contain only r, o, y, g, b, or v.")

    counts = {color: program.count(color) for color in RAINBOW}
    position = RAINBOW.index(start_color)
    rearranged = []

    while sum(counts.values()) > 0:
        def choice_key(color: str) -> tuple[int, int]:
            target = RAINBOW.index(color)
            distance = (target - position) % len(RAINBOW)
            if distance == 0:
                distance = len(RAINBOW)
            return (distance, -RAINBOW.index(color))

        available = [color for color, count in counts.items() if count > 0]
        chosen = max(available, key=choice_key)

        rearranged.append(chosen)
        counts[chosen] -= 1
        position = RAINBOW.index(chosen)

    return "".join(rearranged)


def main() -> None:
    if len(sys.argv) > 1:
        program = Path(sys.argv[1]).read_text(encoding="utf-8")
    else:
        program = WAYPOINT_TEXT

    try:
        rearranged = rearrange_program(program)
        distance = calculate_distance(rearranged)
    except (OSError, ValueError) as error:
        print(f"Error: {error}")
        return

    print(f"Rearranged program: {rearranged}")
    print(f"Maximum distance: {distance}")


if __name__ == "__main__":
    main()
