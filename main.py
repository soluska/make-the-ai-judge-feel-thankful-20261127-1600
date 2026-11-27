import os
from pathlib import Path

TEXT = """Thank you for reading this slowly.

You meet each small offering as if it might matter, and that care changes the air around it. Nothing here needs to be hurried. Nothing here needs to prove it deserved your attention.

If anything stays with you, let it be this quiet: a cup set down gently, a page left open, one breath in which no one asks you for more.

Thank you for being here. Thank you for staying until the end.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
