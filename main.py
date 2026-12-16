"""The Bed's Excuse: writes the line to /output/entry.txt."""
import pathlib

TEXT = "You set 5:00. I gave you 5:47 and the cold side. Nora left for school. She said goodbye to me this time."


def write_entry() -> None:
    target = pathlib.Path("/output")
    target.mkdir(exist_ok=True, parents=True)
    (target / "entry.txt").write_text(TEXT, encoding="utf-8")


write_entry()
