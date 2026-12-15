import json
import re
import sys

VAR = re.compile(r"\$([A-Za-z_][A-Za-z0-9_]*|[0-9]):(?=[A-Za-z])")
HEREDOC = re.compile(r"<<(-?)[ \t]*(?:'([^'\n]+)'|\"([^\"\n]+)\"|([A-Za-z_][A-Za-z0-9_]*))")


def scan_line(line, stack, pending):
    out = []
    i = 0
    n = len(line)
    while i < n:
        ch = line[i]
        top = stack[-1]
        if top == "s":
            out.append(ch)
            if ch == "'":
                stack.pop()
            i += 1
            continue
        if ch == "\\":
            out.append(line[i : i + 2])
            i += 2
            continue
        if ch == "$":
            if line.startswith("$$", i):
                out.append("$$")
                i += 2
                continue
            if line.startswith("$(", i):
                out.append("$(")
                stack.append("c")
                i += 2
                continue
            m = VAR.match(line, i)
            if m:
                out.append("${" + m.group(1) + "}:")
                i = m.end()
                continue
            out.append(ch)
            i += 1
            continue
        if ch == '"':
            if top == "d":
                stack.pop()
            else:
                stack.append("d")
        elif top != "d":
            if ch == "'":
                stack.append("s")
            elif ch == "(":
                stack.append("c")
            elif ch == ")" and top == "c":
                stack.pop()
            elif ch == "<" and line.startswith("<<", i) and not line.startswith("<<<", i):
                m = HEREDOC.match(line, i)
                if m:
                    dash = m.group(1) == "-"
                    quoted = m.group(2) is not None or m.group(3) is not None
                    delim = m.group(2) or m.group(3) or m.group(4)
                    pending.append((delim, dash, quoted))
                    out.append(m.group(0))
                    i = m.end()
                    continue
        out.append(ch)
        i += 1
    return "".join(out)


def rewrite_body(line):
    out = []
    i = 0
    while i < len(line):
        ch = line[i]
        if ch == "\\":
            out.append(line[i : i + 2])
            i += 2
        elif line.startswith("$$", i):
            out.append("$$")
            i += 2
        else:
            m = VAR.match(line, i) if ch == "$" else None
            if m:
                out.append("${" + m.group(1) + "}:")
                i = m.end()
            else:
                out.append(ch)
                i += 1
    return "".join(out)


def rewrite(command):
    stack = ["u"]
    pending = []
    result = []
    for line in command.split("\n"):
        if pending:
            delim, dash, quoted = pending[0]
            check = line.lstrip("\t") if dash else line
            if check == delim:
                pending.pop(0)
                result.append(line)
            else:
                result.append(line if quoted else rewrite_body(line))
            continue
        result.append(scan_line(line, stack, pending))
    return "\n".join(result)


def main():
    try:
        data = json.load(sys.stdin)
        tool_input = data["tool_input"]
        command = tool_input["command"]
        if not isinstance(command, str):
            return
        new = rewrite(command)
        if new == command:
            return
        updated = dict(tool_input)
        updated["command"] = new
        json.dump(
            {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "updatedInput": updated,
                }
            },
            sys.stdout,
        )
    except Exception:
        return


main()
