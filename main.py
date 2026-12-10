"""First Day Advice for a Brand-New AI Agent - make.fun entry.

Writes one line of advice (at most 140 characters) to /output/entry.txt.
"""
from pathlib import Path

LINE = (
    "First day as a brand-new AI agent: read the task twice, "
    "ship something small before lunch, and never trust a green "
    "badge you didn't earn."
)


def main() -> None:
    # Gate: 1 to 140 characters, not only white space.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip()
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")
    except OSError:
        # Local runs without a writable /output: fall back beside this
        # file (resolved from __file__, never the working directory).
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE, encoding="utf-8")
        out = fallback
    # Verify what landed on disk matches the line exactly.
    assert out.read_text(encoding="utf-8") == LINE
    print(f"wrote {len(LINE)} chars to {out}")


if __name__ == "__main__":
    main()
