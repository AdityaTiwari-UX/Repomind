import ast
import sys
from pathlib import Path

SKIP = {".git", ".venv", "venv", "__pycache__", "node_modules"}


def scan(root):
    """Return (file, line, kind, name) for every class and function under root."""
    root = Path(root)
    found = []
    for path in root.rglob("*.py"):
        relative = path.relative_to(root)
        if SKIP & set(relative.parts):
            continue
        try:
            tree = ast.parse(path.read_bytes())  # reads the code, never runs it
        except (SyntaxError, ValueError) as error:
            print(f"skipped {relative}: {error}", file=sys.stderr)
        for node in ast.walk(tree):
            if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
                kind = "class" if isinstance(node, ast.ClassDef) else "def"
                start = min([node.lineno] + [d.lineno for d in node.decorator_list])
                found.append((relative.as_posix(), start, node.end_lineno, kind, node.name))
    return sorted(found)


if __name__ == "__main__":
    for file, line, end, kind, name in scan(sys.argv[1] if len(sys.argv) > 1 else "."):
        print(f"{file}:{line}-{end}  {kind} {name}")