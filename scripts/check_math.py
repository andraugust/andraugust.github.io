#!/usr/bin/env python3
"""Check (and optionally fix) math formatting in the site's Markdown files.

Rules:
  1. Inline math uses $$...$$, never single $...$.
     (A literal dollar sign can be written as \\$.)
  2. Display math is a block whose opening and closing $$ each sit alone on
     their own line, with exactly two blank lines above and two below.

Code (fenced blocks and `inline code`) and YAML front matter are ignored.

Usage:
  python3 scripts/check_math.py [--fix] [files...]

With no files, checks every tracked .md file except README.md and the
.claude/ and old/ directories. With --fix, rewrites the files to follow the
rules first, then reports anything it could not fix. Exits 1 if any problem
remains.
"""
import re
import subprocess
import sys

EXCLUDE_PREFIXES = (".claude/", "old/")
EXCLUDE_FILES = {"README.md"}

FENCE = re.compile(r"^\s*(```|~~~)")
INLINE_CODE = re.compile(r"`+[^`]*`+")
INLINE_MATH = re.compile(r"\$\$.*?\$\$")
ESCAPED_DOLLAR = re.compile(r"\\\$")
# Matches, in priority order: existing $$...$$, an escaped \$, or a $...$ pair.
INLINE_TOKEN = re.compile(r"\$\$.*?\$\$|\\\$|\$((?:\\\$|[^$])+?)\$")


def default_files():
    out = subprocess.run(
        ["git", "ls-files", "*.md"], capture_output=True, text=True, check=True
    ).stdout.split()
    return [
        f
        for f in out
        if f not in EXCLUDE_FILES and not f.startswith(EXCLUDE_PREFIXES)
    ]


def is_blank(line):
    return line.strip() == ""


def mask(line):
    """Line with inline code and escaped dollars removed."""
    return ESCAPED_DOLLAR.sub("", INLINE_CODE.sub("", line))


def body_start(lines):
    """Index of the first line after YAML front matter (0 if none)."""
    if lines and lines[0].strip() == "---":
        for j in range(1, len(lines)):
            if lines[j].strip() == "---":
                return j + 1
    return 0


def is_one_line_display(lines, i):
    """A $$...$$ that fills a whole paragraph renders as display math."""
    s = mask(lines[i]).strip()
    if s.startswith("$$\\newcommand"):
        return False  # macro definitions, not an equation
    return (
        len(s) > 4
        and INLINE_MATH.fullmatch(s) is not None
        and (i == 0 or is_blank(lines[i - 1]))
        and (i + 1 >= len(lines) or is_blank(lines[i + 1]))
    )


# --------------------------------------------------------------------------
# Fixing
# --------------------------------------------------------------------------

def fix_inline(line):
    """Turn $x$ into $$x$$, leaving code spans, \\$ and existing $$x$$ alone."""
    def repl(m):
        if m.group(1) is None:
            return m.group(0)
        return "$$" + m.group(1) + "$$"

    parts = []
    pos = 0
    for code in INLINE_CODE.finditer(line):
        parts.append(INLINE_TOKEN.sub(repl, line[pos:code.start()]))
        parts.append(code.group(0))
        pos = code.end()
    parts.append(INLINE_TOKEN.sub(repl, line[pos:]))
    return "".join(parts)


def fix_delimiters(lines, start):
    """Put display $$ on their own lines and convert single-$ inline math."""
    out = lines[:start]
    in_fence = in_display = False
    for i in range(start, len(lines)):
        line = lines[i]
        s = line.strip()
        if FENCE.match(line):
            in_fence = not in_fence
            out.append(line)
            continue
        if in_fence:
            out.append(line)
            continue
        if in_display:
            if s == "$$":
                in_display = False
                out.append(line)
            elif s.endswith("$$") and mask(line).count("$$") % 2 == 1:
                # "x = 1 $$" closing a block: move $$ to its own line.
                out += [line.rstrip()[:-2].rstrip(), "$$"]
                in_display = False
            else:
                out.append(line)
            continue
        if s == "$$":
            in_display = True
            out.append(line)
            continue
        if s.startswith("$$") and mask(line).count("$$") % 2 == 1:
            # "$$x = 1" opening a block: move $$ to its own line.
            out += ["$$", s[2:].strip()]
            in_display = True
            continue
        if is_one_line_display(lines, i):
            out += ["$$", fix_inline(s[2:-2].strip()), "$$"]
            continue
        out.append(fix_inline(line))
    return out


def fix_spacing(lines, start):
    """Exactly two blank lines around every display block."""
    out = lines[:start]
    in_fence = in_display = False
    after_block = False  # just closed a block; swallowing blank lines
    for i in range(start, len(lines)):
        line = lines[i]
        s = line.strip()
        if after_block:
            if is_blank(line):
                continue
            out += ["", ""]
            after_block = False
        if FENCE.match(line):
            in_fence = not in_fence
        elif not in_fence and s == "$$":
            if not in_display:
                while len(out) > start and is_blank(out[-1]):
                    out.pop()
                if len(out) > start:
                    out += ["", ""]
                in_display = True
            else:
                in_display = False
                after_block = True
        out.append(line)
    return out


def fix_file(path):
    with open(path, encoding="utf-8") as f:
        original = f.read()
    ends_with_newline = original.endswith("\n")
    lines = original.split("\n")
    if ends_with_newline:
        lines.pop()
    start = body_start(lines)
    lines = fix_spacing(fix_delimiters(lines, start), start)
    fixed = "\n".join(lines) + ("\n" if ends_with_newline else "")
    if fixed != original:
        with open(path, "w", encoding="utf-8") as f:
            f.write(fixed)
        return True
    return False


# --------------------------------------------------------------------------
# Checking
# --------------------------------------------------------------------------

def count_blank(lines, start, step):
    """Count consecutive blank lines starting at index `start`, moving by `step`.
    Returns (count, hit_file_boundary)."""
    n = 0
    i = start
    while 0 <= i < len(lines) and is_blank(lines[i]):
        n += 1
        i += step
    return n, not (0 <= i < len(lines))


def check_file(path):
    errors = []
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")

    start = body_start(lines)
    in_fence = False
    in_display = False
    display_open = None

    for i in range(start, len(lines)):
        line = lines[i]
        lineno = i + 1

        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        if line.strip() == "$$":
            if not in_display:
                in_display = True
                display_open = lineno
                n, edge = count_blank(lines, i - 1, -1)
                if n != 2 and not (edge or i - n <= start):
                    errors.append(
                        (lineno, f"display math needs exactly 2 blank lines above (found {n})")
                    )
            else:
                in_display = False
                n, edge = count_blank(lines, i + 1, +1)
                if n != 2 and not edge:
                    errors.append(
                        (lineno, f"display math needs exactly 2 blank lines below (found {n})")
                    )
            continue

        if in_display:
            if "$" in mask(line):
                errors.append((lineno, "stray $ inside display math block"))
            continue

        text = mask(line)
        if text.count("$$") % 2 == 1:
            errors.append(
                (lineno, "unbalanced $$: display math must put $$ alone on its own line")
            )
            if text.strip().startswith("$$"):
                in_display, display_open = True, lineno
            continue
        if is_one_line_display(lines, i):
            errors.append(
                (lineno, "display math should put $$ on their own lines, not '$$ ... $$' on one line")
            )
            continue
        if "$" in INLINE_MATH.sub("", text):
            errors.append(
                (lineno, "single $ found: use $$...$$ for inline math (or \\$ for a literal dollar sign)")
            )

    if in_display:
        errors.append((display_open, "display math block opened here is never closed"))

    return errors


def main(argv):
    args = argv[1:]
    fix = "--fix" in args
    files = [a for a in args if a != "--fix"] or default_files()
    files = [
        f for f in files
        if f.endswith(".md") and f not in EXCLUDE_FILES and not f.startswith(EXCLUDE_PREFIXES)
    ]
    if not files:
        return 0

    if fix:
        for path in files:
            if fix_file(path):
                print(f"fixed {path}")

    total = 0
    for path in files:
        for lineno, msg in check_file(path):
            total += 1
            # ::error format makes GitHub Actions annotate the line in the diff.
            print(f"::error file={path},line={lineno}::{msg}")
    if total:
        print(f"\n{total} math formatting problem(s) found.")
        if not fix:
            print("Run `python3 scripts/check_math.py --fix` to fix what can be fixed automatically.")
        return 1
    print(f"Math formatting OK ({len(files)} files checked).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
