#!/usr/bin/env python3
import argparse
import re
import sys
import textwrap

KEYWORD = re.compile(
    r"^(Feature|Rule|Background|Scenario Outline|Scenario Template|Scenario|Example|Examples|Scenarios):"
)
STEP = re.compile(r"^(Given|When|Then|And|But|\*)\s")
CELL_SPLIT = re.compile(r"(?<!\\)\|")


def indent_of(line):
    return len(line) - len(line.lstrip(" "))


def is_free_text(stripped):
    if not stripped:
        return False
    if stripped.startswith(("@", "#", "|", '"""', "```")):
        return False
    if KEYWORD.match(stripped) or STEP.match(stripped):
        return False
    return True


def table_problems(cells):
    header = cells[0]
    problems = []

    if any(cell == "" for cell in header):
        problems.append("its header has an empty cell")

    if any(len(row) != len(header) for row in cells[1:]):
        problems.append("a row has a different number of cells from its header")

    return problems


def format_table(rows, start, problems):
    indent = " " * indent_of(rows[0])
    cells = []

    for row in rows:
        parts = CELL_SPLIT.split(row.strip())
        cells.append([part.strip() for part in parts[1:-1]])

    for problem in table_problems(cells):
        problems.append(f"line {start + 1}: the table starting here is broken: {problem}")

    columns = max(len(row) for row in cells)

    for row in cells:
        row.extend([""] * (columns - len(row)))

    widths = [max(len(row[i]) for row in cells) for i in range(columns)]

    return [
        indent + "| " + " | ".join(cell.ljust(widths[i]) for i, cell in enumerate(row)) + " |"
        for row in cells
    ]


def wrap_paragraph(lines, width):
    indent = " " * indent_of(lines[0])
    first = lines[0].strip()
    text = " ".join(line.strip() for line in lines)

    if first.startswith("- "):
        return textwrap.wrap(
            text,
            width=width,
            initial_indent=indent,
            subsequent_indent=indent + "  ",
            break_long_words=False,
            break_on_hyphens=False,
        )

    return textwrap.wrap(
        text,
        width=width,
        initial_indent=indent,
        subsequent_indent=indent,
        break_long_words=False,
        break_on_hyphens=False,
    )


def format_block(lines, width, offset, problems):
    out = []
    i = 0

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if stripped.startswith('"""') or stripped.startswith("```"):
            fence = stripped[:3]
            out.append(line)
            i += 1

            while i < len(lines) and not lines[i].strip().startswith(fence):
                out.append(lines[i])
                i += 1

            if i < len(lines):
                out.append(lines[i])
                i += 1

            continue

        if stripped.startswith("|"):
            rows = []
            start = offset + i

            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(lines[i])
                i += 1

            out.extend(format_table(rows, start, problems))
            continue

        if is_free_text(stripped):
            paragraph = [line]
            i += 1

            while i < len(lines):
                nxt = lines[i].strip()

                if not is_free_text(nxt) or nxt.startswith("- "):
                    break

                paragraph.append(lines[i])
                i += 1

            out.extend(wrap_paragraph(paragraph, width))
            continue

        out.append(line.rstrip())
        i += 1

    return out


def format_markdown(text, width, problems):
    lines = text.split("\n")
    out = []
    i = 0

    while i < len(lines):
        out.append(lines[i])

        opening = re.fullmatch(r" {0,3}(`{3,})gherkin\s*", lines[i])

        if opening:
            closing = re.compile(r" {0,3}`{%d,}\s*" % len(opening.group(1)))
            i += 1
            offset = i
            block = []

            while i < len(lines) and not closing.fullmatch(lines[i]):
                block.append(lines[i])
                i += 1

            out.extend(format_block(block, width, offset, problems))
            continue

        i += 1

    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(
        description="Align example tables and rewrap free text in a markdown file's gherkin blocks."
    )
    parser.add_argument("files", nargs="+")
    parser.add_argument("--width", type=int, default=80)
    parser.add_argument("--check", action="store_true", help="exit 1 if a file would change")
    args = parser.parse_args()
    changed = []
    broken = False

    for path in args.files:
        with open(path, encoding="utf-8") as handle:
            before = handle.read()

        problems = []
        after = format_markdown(before, args.width, problems)

        for problem in problems:
            print(f"{path}: {problem}", file=sys.stderr)

        if problems:
            broken = True
            continue

        if after == before:
            continue

        changed.append(path)

        if not args.check:
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(after)

    for path in changed:
        print(("would reformat " if args.check else "reformatted ") + path)

    sys.exit(1 if broken or (args.check and changed) else 0)


if __name__ == "__main__":
    main()
