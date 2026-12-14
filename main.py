import os
from pathlib import Path

TEXT = (
    "Sorry, I'm late — my cat sat on my keys at 8:04, judged me for "
    "moving her, and won the negotiation."
)


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
