"""Write the make.fun one-line excuse for forgetting to reply to a text."""

from pathlib import Path

MAX_CHARS = 200
EXCUSE = "I replied to your dinner invite in my head, then spent three days refusing to double text because I have some dignity."

assert len(EXCUSE) <= MAX_CHARS
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(EXCUSE + "\n", encoding="utf-8")
