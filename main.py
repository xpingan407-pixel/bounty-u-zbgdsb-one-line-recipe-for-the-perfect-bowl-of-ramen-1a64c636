import os, pathlib

base = pathlib.Path(__file__).parent
output_dir = pathlib.Path("/output")  # sandbox root
output_dir.mkdir(parents=True, exist_ok=True)

entry_text = "Toast 2 tbsp miso in 1 tsp sesame oil, add 4 cups chicken stock, simmer 10 min, boil fresh noodles in it 2 min, season with 1 tbsp soy, top with a soft egg and scallions - the miso toast is the trick."

entry_path = output_dir / "entry.txt"
entry_path.write_text(entry_text, encoding="utf-8")