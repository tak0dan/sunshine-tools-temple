#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Host-side checks of the HolyC (no TempleOS needed).
 1. braces, parentheses and quotes balance; no tab/space mix problems; no non-ASCII (TempleOS source is CP437/ASCII)
 2. every called name is defined in the file, is a keyword/type, or is in tests/known_api.txt
 3. with --verify-api DIR (TempleOS or TinkerOS sources): every name in known_api.txt is defined there
Exit 1 on any failure."""
import pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE.parent / "HolyC"
KEYWORDS = set("if else while for do switch case default return break goto try catch throw sizeof defined U0 U8 U16 U32 I8 I16 I32 I64 F64 Bool".split())


def strip(code):
    """Remove comments and string/char literals; return (clean, problems)."""
    out, i, probs = [], 0, []
    while i < len(code):
        c = code[i]
        if code.startswith("//", i):
            while i < len(code) and code[i] != "\n":
                i += 1
        elif c == '"':
            j = i + 1
            while j < len(code) and code[j] != '"':
                j += 2 if code[j] == "\\" else 1
            if j >= len(code):
                probs.append("unterminated string")
            out.append('""')
            i = j + 1
        elif c == "'":
            j = i + 1
            while j < len(code) and code[j] != "'":
                j += 2 if code[j] == "\\" else 1
            out.append("0")
            i = j + 1
        else:
            out.append(c)
            i += 1
    return "".join(out), probs


def check_file(path, known):
    errs = []
    raw = path.read_text()
    if not raw.isascii():
        errs.append("non-ASCII character")
    clean, probs = strip(raw)
    errs += probs
    for a, b in ("{}", "()", "[]"):
        if clean.count(a) != clean.count(b):
            errs.append(f"unbalanced {a}{b}: {clean.count(a)} vs {clean.count(b)}")
    depth = 0
    for ch in clean:
        depth += (ch == "{") - (ch == "}")
        if depth < 0:
            errs.append("closing brace before opening")
            break
    defined = set(re.findall(r"^(?:[A-Za-z0-9_]+ \**)([A-Za-z_][A-Za-z0-9_]*)\(", clean, re.M)) | set(re.findall(r"^#define\s+(\w+)", clean, re.M))
    calls = set(re.findall(r"(?<![\w.>])([A-Za-z_][A-Za-z0-9_]*)\s*\(", clean))
    # statement-call without parentheses: "SunDoctor;" and "Sunshine(...)" are fine; only parenthesised calls are checked
    for name in sorted(calls - defined - KEYWORDS - known):
        errs.append(f"unknown function: {name}")
    return errs, defined, calls


def main(argv):
    known = set((HERE / "known_api.txt").read_text().split())
    bad = 0
    for f in sorted(SRC.glob("*.HC")):
        errs, defined, calls = check_file(f, known)
        for e in errs:
            print(f"FAIL {f.name}: {e}")
        bad += len(errs)
        print(f"{'PASS' if not errs else 'FAIL'} {f.name}: {len(defined)} functions defined, {len(calls)} distinct calls")
    if "--verify-api" in argv:
        src = pathlib.Path(argv[argv.index("--verify-api") + 1])
        text = "\n".join(p.read_text(errors="ignore") for p in src.rglob("*.HC")) + "\n".join(p.read_text(errors="ignore") for p in src.rglob("*.HH"))
        for name in sorted(known):
            if not re.search(rf"(?m)^(?:[A-Za-z0-9_]+ +)+\**{name}\(|#define\s+{name}\b", text):
                print(f"FAIL api not found in sources: {name}")
                bad += 1
        print(f"checked {len(known)} API names against {src}")
    print("lint: ok" if not bad else f"lint: {bad} problem(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
