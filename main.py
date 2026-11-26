import os

# One-line diagnosis in a calm clinical voice: a concrete human habit
# (compulsive inbox refreshing) with the twist landing at the end.
ENTRY = "Diagnosis: chronic inbox-refresh syndrome. Patient checks email 400 times a day, answers none, and calls it productivity. Prognosis: the inbox will outlive him."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
