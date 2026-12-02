#!/usr/bin/env bash
set -u

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
HOOK="$ROOT/plugins/lightcycle/hooks/bootstrap.sh"
failures=0

run_hook() {
  sandbox="$(mktemp -d)"
  mkdir -p "$sandbox/bin" "$sandbox/data"
  for cmd in lc pipx git; do
    printf '#!/usr/bin/env bash\necho "%s $*" >> "%s/calls"\n' "$cmd" "$sandbox" > "$sandbox/bin/$cmd"
    chmod +x "$sandbox/bin/$cmd"
  done
  touch "$sandbox/calls"
  env -u LC_WORKER "$@" PATH="$sandbox/bin:/usr/bin:/bin" HOME="$sandbox" \
    CLAUDE_PLUGIN_DATA="$sandbox/data" CLAUDE_PLUGIN_ROOT="$ROOT/plugins/lightcycle" \
    bash "$HOOK" > "$sandbox/out" 2>&1
  status=$?
  calls="$(cat "$sandbox/calls")"
  out="$(cat "$sandbox/out")"
  rm -rf "$sandbox"
}

fail() {
  echo "FAIL: $1"
  failures=$((failures + 1))
}

run_hook LC_WORKER=1
[ "$status" -eq 0 ] || fail "worker run exited $status"
[ -z "$calls" ] || fail "worker run invoked commands: $calls"
[ -z "$out" ] || fail "worker run printed output: $out"

run_hook
[ "$status" -eq 0 ] || fail "session run exited $status"
printf '%s\n' "$calls" | grep -qx 'lc upgrade' || fail "session run did not invoke lc upgrade: $calls"
printf '%s\n' "$calls" | grep -qx 'lc init' || fail "session run did not invoke lc init: $calls"

if [ "$failures" -ne 0 ]; then
  exit 1
fi
echo "ok: a worker skips lc upgrade and lc init; a session runs both"
