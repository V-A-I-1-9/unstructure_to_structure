import ast
import re
import subprocess
import sys

from llm_client import generate
from schemas import CONTRACTS

LIMIT = 16000
MODES = ("Organize notes", "Python outline", "Format Python", *CONTRACTS)


def organize_notes(source):
    sections = {}
    heading = "Notes"
    for raw in source.splitlines():
        line = raw.strip()
        if not line:
            continue
        if (
            line.startswith("# ")
            or re.fullmatch(r"#{2,6}\s+.+", line)
            or (line.endswith(":") and len(line) <= 80)
        ):
            heading = line.lstrip("# ").rstrip(":").strip() or "Notes"
            sections.setdefault(heading, [])
            continue
        item = re.sub(r"^(?:[-*•]|\d+[.)])\s+", "", line)
        sections.setdefault(heading, []).append(item)
    return {
        "sections": [
            {"heading": key, "points": points} for key, points in sections.items()
        ]
    }


def python_outline(source):
    try:
        tree = ast.parse(source)
        compile(
            tree, "<source>", "exec"
        )  # Validate scope rules without executing the code.
    except SyntaxError as exc:
        raise ValueError(
            f"Python syntax error on line {exc.lineno}: {exc.msg}."
        ) from None
    except (RecursionError, OverflowError):
        raise ValueError(
            "This source is too deeply nested. Try a smaller excerpt."
        ) from None
    imports = []
    definitions = []

    def walk(parent, scope):
        for node in ast.iter_child_nodes(parent):
            child_scope = scope
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                imports.append({"line": node.lineno, "statement": ast.unparse(node)})
            elif isinstance(
                node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)
            ):
                child_scope = (*scope, node.name)
                kind = "class" if isinstance(node, ast.ClassDef) else "function"
                if isinstance(node, ast.AsyncFunctionDef):
                    kind = "async function"
                definitions.append(
                    {
                        "name": ".".join(child_scope),
                        "kind": kind,
                        "line": node.lineno,
                        "end_line": node.end_lineno,
                    }
                )
            walk(node, child_scope)

    try:
        walk(tree, ())
    except RecursionError:
        raise ValueError(
            "This source is too deeply nested. Try a smaller excerpt."
        ) from None
    return {
        "lines": len(source.splitlines()),
        "imports": imports,
        "definitions": definitions,
    }


def transform(mode, source, api_key=None):
    if not source.strip():
        raise ValueError("Add some source material first.")
    if len(source) > LIMIT:
        raise ValueError(f"Use up to {LIMIT:,} characters per transformation.")
    if mode == "Organize notes":
        return organize_notes(source)
    if mode == "Python outline":
        return python_outline(source)
    if mode == "Format Python":
        try:
            formatted = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "ruff",
                    "format",
                    "--isolated",
                    "--no-cache",
                    "-",
                ],
                check=False,
                input=source,
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=8,
            )
        except subprocess.TimeoutExpired:
            raise ValueError(
                "Formatting took too long. Try a smaller excerpt."
            ) from None
        if formatted.returncode:
            detail = next(
                (
                    line
                    for line in formatted.stderr.splitlines()
                    if "parse" in line.lower()
                ),
                "",
            )
            raise ValueError(
                detail or "Could not format this Python source. Check its syntax."
            )
        return {"code": formatted.stdout}
    if mode in CONTRACTS:
        return generate(mode, source, api_key)
    raise ValueError("Choose a supported transformation.")
