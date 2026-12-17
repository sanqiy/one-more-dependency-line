"""Excuse for needing just one more dependency.

Angles considered: is-even/is-odd (overused), a package that brings
300 transitive friends (everyone writes that), and an abandoned
maintainer joke. The uninstall-as-a-feature twist felt fresher:
the cure itself arrives with its own dependency tree.
"""
from pathlib import Path

LINE = (
    "I need just one more dependency: a 4KB package to remove the other 412 — "
    "it ships with 38 friends of its own, but at least they're all here to help uninstall."
)

def emit(text: str) -> None:
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(text + "\n", encoding="utf-8")

if __name__ == "__main__":
    assert len(LINE) <= 200
    emit(LINE)
