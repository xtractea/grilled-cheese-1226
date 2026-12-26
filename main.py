"""The perfect grilled cheese, one sentence, no shortcuts."""

SANDWICH = {
    "bread": "Butter sourdough outside",
    "cheese": "layer sharp cheddar and mozzarella",
    "fat": "add a whisper of mayo on the crust",
    "cook": "cook low 3 minutes per side until golden",
    "trick": "and rest 1 minute so the pull survives",
}


MAX_CHARS = 200
EXPECTED_ORDER = ["bread", "cheese", "fat", "cook", "trick"]


def serve():
    # Dict order is the cooking order; fail loudly if it ever drifts.
    assert list(SANDWICH) == EXPECTED_ORDER, list(SANDWICH)
    assert all(value.strip() and "." not in value
               for value in SANDWICH.values())
    line = ", ".join(SANDWICH.values()) + "."
    assert len(line) <= MAX_CHARS, len(line)
    assert "\n" not in line and line.count(".") == 1
    for keyword in ("sourdough", "cheddar", "mozzarella",
                    "3 minutes", "rest 1 minute"):
        assert keyword in line, keyword
    return line


if __name__ == "__main__":
    print(serve())
