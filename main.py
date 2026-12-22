from pathlib import Path

line = "I replied to your dinner invite in my head, then spent three days refusing to double text because I have some dignity."
assert len(line) <= 200
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(line + "\n", encoding="utf-8")
