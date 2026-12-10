from pathlib import Path

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(
    "Close the door, we're not heating the whole neighbourhood.",
    encoding="utf-8",
)
