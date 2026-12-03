from pathlib import Path

TEXT = """Elote-Chorizo Fried Rice
400g cold plain cooked rice; 150g Mexican chorizo, casing off; 2 beaten eggs; 120g frozen corn, thawed/patted dry; 1 poblano, 1cm dice; 1 onion, diced; 3 garlic cloves, minced; 40g cotija; 1 tbsp pepitas; 1 tbsp crema.
Glaze: 2 tsp Maggi seasoning, 1 tbsp lime juice, 1 tsp honey, 1 tsp chipotle powder, 1/2 tsp each cumin/oregano/salt.
32cm wok, med-high: crumble-fry chorizo 5min; out, keep only 1tbsp fat. High: corn/poblano 1 layer, untouched 2min, toss 2min till charred; out. Medium: onion 3min, garlic 30s; aside, scramble eggs 1min. Rice: toss/press clumps 3min. Return all; glaze round hot edge, toss 1min. Off heat fold in half cotija; top crema drizzle, pepitas, rest cotija. Taste/salt.
Variations: mushroom 250g sliced, 1tbsp oil, 8min till water gone, +1tsp chipotle, 1/2tsp each cumin/salt, 1min; shrimp 200g peeled, same oil/seasoning, 1min/side.
Tips: separate: spread/chill rice 30min; smoky: smoking wok, don't stir; never soggy: batch if crowded."""

assert 960 <= len(TEXT) <= 1000
out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(TEXT, encoding="utf-8")
