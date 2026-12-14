import os
from pathlib import Path

# The alarm clock's excuse, in its own voice: unplugged for the vacuum,
# it has blinked 12:00 ever since and lost all sense of when 7 A.M. is.
LINE = (
    "I've blinked 12:00 since you unplugged me for the vacuum; "
    "by 7 A.M. I honestly thought it was midnight, yesterday, forever."
)


def main():
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
