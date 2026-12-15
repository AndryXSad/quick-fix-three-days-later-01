"""Write one status line: a quick fix that quietly became a rewrite."""

import os

LINE = (
    "Status: ✅ five-minute fix shipped! Three days and one full rewrite "
    "later, the bug is gone — mainly because the app it lived in is gone "
    "too. Clean slate, all green! ✨"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
