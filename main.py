from pathlib import Path

# One-sentence office joke.

Path("/output/entry.txt").write_text(
    'The calendar invite said "optional", which in office language means your absence will be remembered.',
    encoding="utf-8",
)
