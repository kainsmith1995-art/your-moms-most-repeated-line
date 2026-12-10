from pathlib import Path

LINE = "Close the door, we're not heating the whole neighbourhood."

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(
    LINE,
    encoding="utf-8",
)
