"""The perfect grilled cheese, one sentence, no shortcuts."""

SANDWICH = {
    "bread": "Butter sourdough outside",
    "cheese": "layer sharp cheddar and mozzarella",
    "fat": "add a whisper of mayo on the crust",
    "cook": "cook low 3 minutes per side until golden",
    "trick": "and rest 1 minute so the pull survives",
}


def serve():
    line = ", ".join(SANDWICH.values()) + "."
    assert len(line) <= 200, len(line)
    for keyword in ("sourdough", "cheddar", "3 minutes", "rest"):
        assert keyword in line, keyword
    return line


print(serve())
