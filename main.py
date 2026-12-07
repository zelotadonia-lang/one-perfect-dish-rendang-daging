"""Write the one perfect dish to /output/entry.txt.

The entry is a single recipe text. Running this script writes that
text, byte for byte and with no trailing newline, to the output file
the bounty expects, and also prints it so a human can read it.
"""

from pathlib import Path

# The recipe itself, kept as one plain string.
RECIPE = (
    "Rendang Daging Minang, serves 6. Beef simmered for hours in coconut milk "
    "and spice until the sauce dries to a dark, oily paste that clings to every "
    "piece. Ingredients: 800g beef shin cubed, 800ml coconut milk, 100g red "
    "chili paste, 5 shallots, 3 garlic cloves, 2cm galangal, 2cm turmeric, 2 "
    "lemongrass stalks, 3 salam leaves, 1 tbsp tamarind water, salt. 1. Blend "
    "chili paste, shallots, garlic, galangal and turmeric. 2. Simmer the paste "
    "in coconut milk 10 minutes on medium heat until the oil separates. 3. Add "
    "beef, lemongrass and salam. 4. Cook on low heat 3 hours, stirring every 15 "
    "minutes, until the milk dries and the meat turns dark brown. 5. Add "
    "tamarind and salt; cook 15 minutes more until the oil glistens. The beef "
    "is tender and dark, the sauce is pure spice and coconut oil, and it tastes "
    "better the next day. Tip: never rush with high heat; the milk splits and "
    "the rendang turns grey."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly the recipe text, nothing added at the end.
    OUTPUT_PATH.write_text(RECIPE, encoding="utf-8")
    print(RECIPE)


if __name__ == "__main__":
    main()
