# Write a 20-minute rescue plan for oversalted soup
import os
from pathlib import Path

output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)

TEXT = """Soup Fix
1. Remove 4 cups of broth and replace with 4 cups of hot water, saving the removed liquid in a bowl for later use.
2. Add two small diced potatoes and two cups of frozen vegetables, then cover and simmer for ten minutes until soft.
3. Taste the soup, and if it is still too salty, repeat one one-cup liquid swap before adding one tablespoon of lemon juice and one teaspoon of sugar.
4. Let the pot rest for two minutes, then serve the soup with plain bread or unsalted rice on the side.
Foods and liquid carry much of the salt out of the pot as you add unsalted fresh items."""

file_path = os.path.join(output_dir, "entry.txt")
with open(file_path, "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
