import re
import sys
from pathlib import Path

from scan import scan

STOP = {"a", "an", "and", "the", "is", "of", "in", "to", "when", "instead"}


def words(text):
    """Lowercase words, splitting snake_case and CamelCase, plural 's' removed."""
    parts = {p.lower() for p in re.findall(r"[A-Z]?[a-z]+|[A-Z]+(?![a-z])|\d+", text)}
    return {w[:-1] if len(w) > 3 and w.endswith("s") else w for w in parts - STOP}


def search(root, report, top=5):
    """Rank classes and functions by how many words of the report they contain."""
    wanted = words(report)
    results = []
    for file, start, end, _, name in scan(root):
        lines = Path(root, file).read_text(encoding="utf-8", errors="replace").splitlines()
        matched = wanted & words("\n".join(lines[start - 1:end]))
        if matched:
            results.append((len(matched), file, start, end, name, sorted(matched)))
    results.sort(key=lambda r: (-r[0], r[1], r[2]))
    return results[:top]


if __name__ == "__main__":
    for score, file, start, end, name, matched in search(sys.argv[1], sys.argv[2]):
        print(f"{score}  {file}:{start}-{end}  {name}  {matched}")