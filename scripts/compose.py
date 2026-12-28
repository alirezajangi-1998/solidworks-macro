#!/usr/bin/env python3
"""Compose reusable VBA snippets into a standalone ASCII/CRLF macro. Static checks only."""
import argparse
import re
import sys
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"
HELPERS = ("core", "dimensions", "save")
SUB = re.compile(r"^\s*(?:(?:public|private|static)\s+)*sub\s+(\w+)\s*\(([^()]*)\)", re.I | re.M)
PROC = re.compile(r"^\s*(?:(?:public|private|static)\s+)*(?:sub|function)\s+(\w+)\s*\(", re.I | re.M)

def check(code):
    if not code.strip():
        raise ValueError("empty macro")
    code.encode("ascii")
    if any(ord(c) < 32 and c not in "\r\n\t" for c in code):
        raise ValueError("invalid control character")
    lines = code.splitlines()
    if not lines or lines[0].strip().lower() != "option explicit":
        raise ValueError("Option Explicit must be first")
    if any(line.strip().startswith("```") for line in lines):
        raise ValueError("remove Markdown fences")
    if any(re.match(r"\s*Attribute\s+VB_", line, re.I) for line in lines):
        raise ValueError("remove exported BAS attributes for standalone SWB")
    names = [m.group(1).lower() for m in PROC.finditer(code)]
    if len(names) != len(set(names)):
        raise ValueError("duplicate procedure name")
    subs = list(SUB.finditer(code))
    zero = [m for m in subs if not m.group(2).strip()]
    if not zero or zero[-1].group(1).lower() != "main":
        raise ValueError("main must be the last parameterless Sub")
    if sum(m.group(1).lower() == "main" for m in zero) != 1:
        raise ValueError("expected one parameterless Sub main()")
    if re.search(r"^\s*private\s+sub\s+main\b", code, re.I | re.M):
        raise ValueError("main must be public")
    return code

def compose(body, helpers):
    body = body.replace("\r\n", "\n").replace("\r", "\n").strip()
    if not re.match(r"^Option Explicit\s*(?:\n|$)", body, re.I):
        body = "Option Explicit\n\n" + body
    selected = set(helpers)
    if selected - set(HELPERS):
        raise ValueError("unknown helper: " + ", ".join(sorted(selected - set(HELPERS))))
    if selected:
        selected.add("core")
    modules = [body] + [(ASSETS / (h + ".vba")).read_text(encoding="ascii").strip()
                        for h in HELPERS if h in selected]
    return check("\n\n".join(modules) + "\n").replace("\n", "\r\n").encode("ascii")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("body", type=Path, nargs="?")
    parser.add_argument("--helpers", default="core")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--check", type=Path)
    args = parser.parse_args()
    try:
        if args.check:
            if args.body or args.output:
                raise ValueError("use --check alone")
            raw = args.check.read_bytes()
            check(raw.decode("ascii"))
            if args.check.suffix.lower() == ".swb" and (b"\n" in raw.replace(b"\r\n", b"") or b"\r" in raw.replace(b"\r\n", b"")):
                raise ValueError("SWB must use CRLF line endings")
            print("Static format/entry-point checks passed; not compiled or run.")
            return 0
        if not args.body:
            raise ValueError("provide body source or --check file")
        result = compose(args.body.read_text(encoding="ascii"), [h.strip() for h in args.helpers.split(",") if h.strip()])
        if args.output:
            if args.output.suffix.lower() not in (".swb", ".bas", ".vba"):
                raise ValueError("output must be .swb, .bas, or .vba (not binary .swp)")
            with args.output.open("xb") as f:
                f.write(result)
        else:
            sys.stdout.buffer.write(result)
        return 0
    except (ValueError, OSError, UnicodeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
