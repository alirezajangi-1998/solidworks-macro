#!/usr/bin/env python3
"""Compose one reusable VBA module; BAS by default with a .bas output path. Static checks only."""
import argparse
import re
import sys
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"
HELPERS = ("core", "dimensions", "save")
SUB = re.compile(r"^[ \t]*(?:(public|private|static)[ \t]+)*sub[ \t]+(\w+)[ \t]*\(([^()]*)\)", re.I | re.M)
PROC = re.compile(r"^[ \t]*(?:(?:public|private|static)[ \t]+)*(?:sub|function)[ \t]+(\w+)[ \t]*\(", re.I | re.M)
HEADER = re.compile(r'^Attribute VB_Name = "([A-Za-z][A-Za-z0-9_]{0,30})"$', re.I)
NAME = re.compile(r"^[A-Za-z][A-Za-z0-9_]{0,30}$")
HELPER_PROC = re.compile(
    r"^[ \t]*(?:Private|Public)[ \t]+(?:Sub|Function)[ \t]+(\w+)[ \t]*\(.*?^[ \t]*End[ \t]+(?:Sub|Function)[ \t]*$",
    re.I | re.M | re.S,
)


def called_helpers(body, groups):
    # Small, controlled snippets; pick only referenced procedures and their transitive dependencies.
    # Mask VBA strings and apostrophe comments to avoid textual mentions counting as calls.
    def identifiers(text):
        text = re.sub(r'"(?:[^"\r\n]|"")*"|\'[^\r\n]*', " ", text)
        return set(w.lower() for w in re.findall(r"\b[A-Za-z][A-Za-z0-9_]*\b", text))
    all_procs = {}
    for group in HELPERS:
        source = (ASSETS / (group + ".vba")).read_text(encoding="ascii")
        for match in HELPER_PROC.finditer(source):
            name = match.group(1).lower()
            if name in all_procs:
                raise ValueError("duplicate bundled helper: " + name)
            all_procs[name] = (group, match.group(0))
    allowed = set(groups) | {"core"} if groups else set(HELPERS)
    defined = {m.group(1).lower() for m in PROC.finditer(body)}
    needed = set()
    pending = identifiers(body) & all_procs.keys() - defined
    while pending:
        name = pending.pop()
        if name in needed:
            continue
        group, source = all_procs[name]
        if group not in allowed:
            raise ValueError("called helper not enabled: " + name + " (enable " + group + ")")
        needed.add(name)
        pending |= (identifiers(source) & all_procs.keys()) - needed - defined
    return [source for name, (_, source) in all_procs.items() if name in needed]



def normalize(code):
    return code.replace("\r\n", "\n").replace("\r", "\n")


def split_header(code):
    lines = normalize(code).splitlines()
    if lines and HEADER.fullmatch(lines[0]):
        return HEADER.fullmatch(lines[0]).group(1), "\n".join(lines[1:]) + "\n"
    return None, normalize(code)


def check(code, fmt="inline"):
    if not code.strip():
        raise ValueError("empty macro")
    code.encode("ascii")
    if any(ord(c) < 32 and c not in "\r\n\t" for c in code):
        raise ValueError("invalid control character")
    module, body = split_header(code)
    if fmt == "bas" and not module:
        raise ValueError('BAS needs a valid first-line Attribute VB_Name = "ModuleName"')
    if fmt != "bas" and module:
        raise ValueError("remove exported BAS attribute from inline/SWB source")
    lines = body.splitlines()
    if not lines or lines[0].strip().lower() != "option explicit":
        raise ValueError("Option Explicit must follow BAS header or be first")
    if any(line.strip().startswith("```") for line in lines):
        raise ValueError("remove Markdown fences")
    if any(re.match(r"\s*Attribute\s+VB_", line, re.I) for line in lines):
        raise ValueError("unexpected BAS attribute; use a single standard module")
    names = [m.group(1).lower() for m in PROC.finditer(body)]
    if len(names) != len(set(names)):
        raise ValueError("duplicate procedure name")
    subs = list(SUB.finditer(body))
    zero = [m for m in subs if not m.group(3).strip()]
    main = [m for m in zero if m.group(2).lower() == "main"]
    if len(main) != 1 or (main[0].group(1) or "").lower() == "private":
        raise ValueError("expected one public parameterless Sub main()")
    if any(m.group(2).lower() != "main" and (m.group(1) or "").lower() != "private" for m in zero):
        raise ValueError("parameterless helpers must be Private; only main is public")
    if fmt == "swb" and zero[-1].group(2).lower() != "main":
        raise ValueError("SWB main must be the last parameterless Sub")
    return code


def compose(body, helpers, fmt="inline", module_name=None):
    if fmt not in ("inline", "bas", "swb"):
        raise ValueError("unsupported format")
    existing, body = split_header(body)
    body = body.strip()
    if re.match(r"^Option Explicit[ \t]*(?:\n|$)", body, re.I) is None:
        body = "Option Explicit\n\n" + body
    selected = set(helpers)
    if selected - set(HELPERS):
        raise ValueError("unknown helper: " + ", ".join(sorted(selected - set(HELPERS))))
    modules = [body] + called_helpers(body, selected)
    code = "\n\n".join(modules) + "\n"
    if fmt == "bas":
        name = module_name or existing or "SolidWorksMacro"
        if not NAME.fullmatch(name):
            raise ValueError("invalid VBA module name")
        code = f'Attribute VB_Name = "{name}"\n' + code
    elif module_name:
        raise ValueError("--module-name is only supported for BAS")
    return check(code, fmt).replace("\n", "\r\n").encode("ascii")


def file_format(path):
    suffix = path.suffix.lower()
    if suffix == ".bas":
        return "bas"
    if suffix == ".swb":
        return "swb"
    if suffix == ".vba":
        return "inline"
    raise ValueError("use .bas (default), .vba or explicitly requested .swb; not binary .swp")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("body", type=Path, nargs="?")
    parser.add_argument("--helpers", default="", help="optional comma-separated permitted groups; auto-detect called helpers by default")
    parser.add_argument("--output", type=Path, help="use .bas by default; omit to print inline VBA")
    parser.add_argument("--module-name", help="optional BAS module name")
    parser.add_argument("--check", type=Path)
    args = parser.parse_args()
    try:
        if args.check:
            if args.body or args.output or args.module_name or args.helpers:
                raise ValueError("use --check alone")
            fmt = file_format(args.check)
            raw = args.check.read_bytes()
            check(raw.decode("ascii"), fmt)
            if fmt in ("swb", "bas") and (b"\n" in raw.replace(b"\r\n", b"") or b"\r" in raw.replace(b"\r\n", b"")):
                raise ValueError("BAS/SWB must use CRLF line endings")
            print("Static format/entry-point checks passed; not compiled or run.")
            return 0
        if not args.body:
            raise ValueError("provide body source or --check file")
        fmt = file_format(args.output) if args.output else "inline"
        result = compose(args.body.read_text(encoding="ascii"), [h.strip() for h in args.helpers.split(",") if h.strip()], fmt, args.module_name)
        if args.output:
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
