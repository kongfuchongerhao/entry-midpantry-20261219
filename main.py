import os

TEXT = """Midnight Peanut-Chili Noodles — 10 min, serves 1
Pantry: 100g spaghetti or 1 instant-noodle block. Sauce: 2 tbsp peanut butter, 1 tbsp soy, 2 tsp rice vinegar/lemon, 1 tsp sugar, 1 tsp chili crisp/oil, 1 small garlic clove, grated.
1. Boil noodles in well-salted water 1 min shy of packet time; save 120ml cooking water, then drain.
2. Meanwhile whisk the sauce in your eating bowl until thick and glossy.
3. Whisk in 3 tbsp hot noodle water until pourable and creamy; add the noodles.
4. Toss 60-90 sec, adding noodle water 1 tbsp at a time, until strands shine and sauce clings, not pools.
5. Top with extra chili crisp; frozen peas (in for the last minute) or a fried egg make it a feast.
Pro tip: build the sauce in the bowl, never the pan — direct heat makes peanut butter seize, while starchy water emulsifies it to silk. Sweetened peanut butter? Skip the sugar."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
