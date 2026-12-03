import os

lines = [
    "Elote-Chorizo Charred Corn Fried Rice",
    "3 cups cold cooked plain rice, loosened; 170g fresh Mexican chorizo (raw, not cured Spanish); 1.5 cups corn, patted dry; 1 poblano, diced; 2 eggs; 3 minced garlic cloves.",
    "Glaze: 1 tbsp minced chipotle in adobo, 2 tsp honey, 1 tbsp lime juice.",
    "1. Medium-high: crumble-fry chorizo 5-6 min; spoon off fat, leaving 1 tbsp. Corn in one layer, undisturbed 3 min to char; poblano 2 min; garlic + 1 tsp cumin 30 sec.",
    "2. High heat: rice in, spread, leave 2 min, toss 2 min. Push aside; scramble eggs in center 45 sec, fold in. Glaze around edge; toss 30 sec, glossy not wet.",
    "3. Off heat, top with 40g crumbled cotija, 1/4 cup cilantro, 2 tbsp toasted pepitas.",
    "Variations: 1) 200g mushrooms + 1 tsp smoked paprika for chorizo, fried dry in 1 tbsp oil. 2) 200g shrimp for chorizo, seared 90 sec/side in 1 tbsp oil, returned last.",
    "Tips: Separate grains: cold dry rice, hot uncrowded pan. Smoky: undisturbed char + chipotle. Never soggy: dry corn, drained fat, glaze last.",
]


def main() -> None:
    text = "\n".join(lines) + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"{path} {len(text)} characters")


if __name__ == "__main__":
    main()
