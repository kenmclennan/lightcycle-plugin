#!/usr/bin/env bash
set -u

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
HOOK="$ROOT/plugins/lightcycle/hooks/zsh-colon.py"
failures=0

fail() {
  echo "FAIL: $1"
  failures=$((failures + 1))
}

run_hook() {
  local input
  input="$(python3 -I -c 'import json,sys; print(json.dumps({"tool_input": {"command": sys.argv[1]}}))' "$1")"
  out="$(printf '%s' "$input" | python3 -I "$HOOK")"
  status=$?
}

rewritten() {
  printf '%s' "$out" | python3 -I -c 'import json,sys; print(json.load(sys.stdin)["hookSpecificOutput"]["updatedInput"]["command"], end="")'
}

expect_rewrite() {
  run_hook "$2"
  if [ "$status" -ne 0 ] || [ -z "$out" ]; then
    fail "$1: expected a rewrite, got status $status output '$out'"
    return
  fi
  got="$(rewritten)"
  [ "$got" = "$3" ] || fail "$1: expected [$3] got [$got]"
}

expect_same() {
  run_hook "$2"
  { [ "$status" -eq 0 ] && [ -z "$out" ]; } || fail "$1: expected no output, got status $status output '$out'"
}

expect_rewrite bare-path '$B:path' '${B}:path'
expect_rewrite bare-modifier 'echo $B:l' 'echo ${B}:l'
expect_same quoted-name '"$B":x'
expect_same single-quoted "'\$B:path'"
expect_same already-braced '${B}:path'
expect_same path-list 'echo $PATH:/usr/bin'
expect_same pid 'echo $$:x'
expect_same escaped 'echo \$B:x'
expect_rewrite positional 'echo $1:h' 'echo ${1}:h'
expect_same two-digit 'echo $10:h'
expect_rewrite double-quoted 'echo "$B:l"' 'echo "${B}:l"'
expect_rewrite substitution "echo \"\$(echo \$B:t)\" '\$B:q'" "echo \"\$(echo \${B}:t)\" '\$B:q'"
expect_rewrite mixed "echo \$B:l '\$B:l'" "echo \${B}:l '\$B:l'"
expect_rewrite heredoc-quoted $'cat <<\'EOF\'\n$B:x\nEOF\necho $B:y' $'cat <<\'EOF\'\n$B:x\nEOF\necho ${B}:y'
expect_rewrite heredoc-bare $'cat <<EOF\n$B:x\nEOF' $'cat <<EOF\n${B}:x\nEOF'

run_hook '$B:path'
once="$(rewritten)"
run_hook "$once"
[ -z "$out" ] || fail "idempotent: second run changed '$once'"

for bad in 'not json' '{}' '{"tool_input": {}}' '{"tool_input": {"command": 5}}'; do
  out="$(printf '%s' "$bad" | python3 -I "$HOOK")"
  status=$?
  { [ "$status" -eq 0 ] && [ -z "$out" ]; } || fail "fail-open: '$bad' gave status $status output '$out'"
done

out="$(printf '%s' '{"tool_input": {"command": "$B:path", "description": "x", "timeout": 5}}' | python3 -I "$HOOK")"
got="$(printf '%s' "$out" | python3 -I -c 'import json,sys; print(json.dumps(json.load(sys.stdin), sort_keys=True))')"
want='{"hookSpecificOutput": {"hookEventName": "PreToolUse", "updatedInput": {"command": "${B}:path", "description": "x", "timeout": 5}}}'
[ "$got" = "$want" ] || fail "keeps-other-keys: got $got"

out="$(printf '%s' '{"tool_input": {"command": "$B:path"}}' | LC_WORKER=1 python3 -I "$HOOK")"
[ -n "$out" ] || fail "worker-env: no rewrite with LC_WORKER=1"

python3 -I - "$ROOT/plugins/lightcycle/hooks/hooks.json" <<'PY' || fail "registered: hooks.json lacks the PreToolUse Bash entry or SessionStart"
import json, sys
h = json.load(open(sys.argv[1]))["hooks"]
pre = h["PreToolUse"]
assert any(e["matcher"] == "Bash" and any("zsh-colon.py" in x["command"] for x in e["hooks"]) for e in pre)
assert any("bootstrap.sh" in x["command"] for e in h["SessionStart"] for x in e["hooks"])
PY

if command -v zsh > /dev/null 2>&1; then
  fixed="$(B=/tmp/x zsh -c 'echo ${B}:path')"
  [ "$fixed" = "/tmp/x:path" ] || fail "zsh: got $fixed"
fi

if [ "$failures" -gt 0 ]; then
  echo "$failures failure(s)"
  exit 1
fi
echo "ok"
