"""Repo hygiene checks for faceless-shorts. Run: python tools/check_repo.py

Checks:
1. faceless_shorts.ipynb is valid notebook JSON.
2. Every code cell compiles (lines starting with ! or % are ignored; top-level await is allowed).
3. Notebook code cells have no saved outputs.
4. No API keys or private keys appear in any text file.
5. No image/audio/video files are committed outside docs/.
"""
import ast
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTEBOOK = os.path.join(ROOT, "faceless_shorts.ipynb")
SKIP_DIRS = {".git", "__pycache__", ".ipynb_checkpoints"}
MEDIA_EXTS = (".mp4", ".mov", ".mp3", ".wav", ".m4a", ".ogg", ".jpg", ".jpeg", ".png", ".webp")
SECRET_PATTERNS = {
    "Google API key": re.compile(r"AIza[0-9A-Za-z_\-]{35}"),
    "GitHub token": re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}"),
    "GitHub fine-grained token": re.compile(r"github_pat_[A-Za-z0-9_]{50,}"),
    "OpenAI-style key": re.compile(r"sk-[A-Za-z0-9]{32,}"),
    "Private key block": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
}

errors = []


def check_notebook():
    try:
        with open(NOTEBOOK, encoding="utf-8") as f:
            nb = json.load(f)
    except FileNotFoundError:
        errors.append("faceless_shorts.ipynb not found")
        return
    except json.JSONDecodeError as e:
        errors.append(f"faceless_shorts.ipynb is not valid JSON: {e}")
        return
    if nb.get("nbformat") != 4 or not isinstance(nb.get("cells"), list):
        errors.append("faceless_shorts.ipynb is not a version 4 notebook")
        return
    code_cells = 0
    for i, cell in enumerate(nb["cells"]):
        if cell.get("cell_type") != "code":
            continue
        code_cells += 1
        lines = cell.get("source", [])
        source = "".join(lines)
        first = source.strip().splitlines()[0][:60] if source.strip() else "(empty)"
        if cell.get("outputs"):
            errors.append(f"cell {i} has saved outputs (clear them before committing): {first}")
        kept = "".join(l for l in source.splitlines(True) if not l.lstrip().startswith(("!", "%")))
        try:
            compile(kept, f"cell {i}", "exec", flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
        except SyntaxError as e:
            errors.append(f"cell {i} has a syntax error on line {e.lineno}: {e.msg} ({first})")
    if code_cells == 0:
        errors.append("notebook has no code cells")
    print(f"notebook: {len(nb['cells'])} cells, {code_cells} code cells checked")


def walk_files():
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            yield os.path.join(base, name)


def check_files():
    scanned = 0
    for path in walk_files():
        rel = os.path.relpath(path, ROOT)
        if rel.lower().endswith(MEDIA_EXTS) and not rel.startswith("docs" + os.sep):
            errors.append(f"media file outside docs/: {rel}")
            continue
        if rel.lower().endswith(MEDIA_EXTS):
            continue
        try:
            with open(path, encoding="utf-8") as f:
                text = f.read()
        except (UnicodeDecodeError, OSError):
            continue
        scanned += 1
        for label, pattern in SECRET_PATTERNS.items():
            if pattern.search(text):
                errors.append(f"possible {label} in {rel}")
    print(f"secret scan: {scanned} text files checked")


check_notebook()
check_files()

if errors:
    print("\nFAILED:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("\nAll checks passed.")
