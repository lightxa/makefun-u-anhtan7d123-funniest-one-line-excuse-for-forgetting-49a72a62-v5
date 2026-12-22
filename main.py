"""Write one funny excuse for forgetting to reply to a text.

The angle: the reply was composed but never sent, and the sender
then spent days feeling ignored by the person still waiting.
"""

from pathlib import Path

ENTRY = (
    "Sorry, I typed a perfect reply, forgot to hit send, and spent "
    "three days quietly offended that you never answered it."
)


def main() -> None:
    output_dir = Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
