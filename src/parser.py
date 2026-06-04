import sys
from pathlib import Path
from typing import Optional


def load_text(source: Optional[str] = None) -> str:
    """Load text from a file or stdin.

    Args:
        source: Path to the input file, or None to read from stdin.

    Returns:
        The text content.
    """
    if source is None or source == "-":
        return sys.stdin.read()

    path = Path(source)
    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {source}")
    return path.read_text(encoding="utf-8")
