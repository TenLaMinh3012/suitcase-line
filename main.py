"""Write the suitcase line to entry.txt."""
import os
TEXT = "You packed three outfits for two days, wore the same hoodie all trip, and brought me home full of sand and one (1) souvenir spoon."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(TEXT)
