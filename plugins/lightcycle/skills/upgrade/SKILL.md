---
name: upgrade
description: Bring an already-set-up machine up to date after the lightcycle engine upgraded - the guided walk through what `lc upgrade` left for the operator. Use this when the SessionStart hook says the engine version changed, when `lc doctor` reports upgrade findings (a blank required config key, a scheduled workflow not enabled, an obsolete config key, an outdated guidance conventions version, non-conforming guidance entries, a reverted guidance entry, a guidance project with no shortcode, a workflow origin behind its tracked ref), or when someone says "I just upgraded lightcycle" / "bring my machine up to date". It is not first-time onboarding - that is `setup`.
---

# Upgrade a lightcycle machine

An engine upgrade replaces the program but leaves operator-owned state as it was: a new required config key is appended blank, and the guidance repo keeps the conventions it was created with. `lc doctor` reports each such leftover as an **upgrade finding**, reported only, never fixed. This skill walks them with the human and clears them. No emdashes.

**Nothing changes without the human's word.** Read and report freely; before writing a config value, opening a PR or filing an item, say what you will do and wait for a yes. Never invent a config value - ask.

## 0. Stop the pool, upgrade, restart

A running pool keeps the old engine code until it is restarted, and a new engine may migrate the store under it. The SessionStart hook can run `lc upgrade` while a pool is up, so check `lc status`. If a pool is running, ask the human, then stop it with `lc stop --drain` (running work finishes, no new worker starts). The drain returns at once and the pool exits later, and `lc upgrade` refuses at once while a long-lived holder (`lc start`, `lc tui`, `lc logs -f`, a worker) is using the venv, so wait until `lc status` shows no pool running before you run it. One-shot `lc` commands are waited for instead: it names them and installs once they exit. Restart with `lc start --detach`: a foreground `lc start` blocks you. Say so if the pool is left on the old code.

## 0a. A blocked engine upgrade

If the SessionStart hook says `lc upgrade` did not complete, or `lc upgrade` exits 1 naming workflow origins, an installed workflow bundle's `requires-engine` excludes the new engine; restarting never clears it. Read the output: it names each blocking origin and its requirement. There are two routes, and the human picks:

- `lc workflow upgrade` for those origins, which pulls a bundle that fits the new engine. Then re-run `lc upgrade`.
- `lc upgrade --force` when no compatible bundle exists yet. This installs an engine the bundle does not declare support for, so say so before running it.

Once `lc upgrade` succeeds, carry on with the migration notes and findings below.

## 0b. 0.7.0 is a breaking release with a store migration

Engine 0.7.0 introduces the step model and migrates the store from schema 1 to 2 when it first opens. The migration is additive, and an engine at the old version still opens a version-2 store because its floor check accepts any version at or above its own, so downgrading works and the old engine ignores the new columns. Stop the pool first (section 0) and do not run `lc upgrade` while work is running. If the human wants a rehearsal, copy the store (a gzipped copy of the live one) and open that copy with the new engine before upgrading the real one; ask, never assume. Then upgrade and restart the pool. The migration backfills each existing closing note onto the step that wrote it and prints how many it matched; read that count back to the human and say if it looks wrong for the size of their store.

## 1. Read the findings

Run `lc doctor --json`. It prints `{category: [finding, ...]}`; each finding has `category` and `message`, and an upgrade finding also has a stable `kind` and a `fix`. This skill handles only these upgrade kinds: `config-key-blank`, `config-key-obsolete`, `schedule-not-enabled`, `guidance-conventions-outdated`, `guidance-entries-nonconforming`, `guidance-entry-reverted` and `guidance-shortcode-missing`. `origin-behind` is not a doctor finding any more: `lc doctor --json` reports it under a separate `updates` key, and it never makes the machine unhealthy (section 6c). Any other finding, including one with a different `kind` such as `step-fork`, `pr-feedback-unwatched`, `guidance-budget-overflow` or `bundle-composition`, is a health problem (a stale pin, an orphan, a missing facet page) - report it, but it is not an upgrade finding; point at `driver` for it, and the machine can still be called current when no upgrade kind remains.

Two `config` kinds belong to the operator's callouts, not to an upgrade: `callout-invalid` (a `callout-<id>` block with a problem, which never runs) and `callout-preflight` (a callout's own prerequisite check failed). Read each finding's `message` and `fix` to the human and apply the fix on their word, which for `callout-invalid` means correcting a key with `lc config set callout-<id>.<key> <value>` or removing the block with `lc config unset callout-<id>`. After an engine release that added the required `principal-outputs` key, every existing callout block lacks it, so each shows as `callout-invalid` and stops running until the key is added (for example `principal-outputs: spec` for a spec view, `code` for a review view); the `setup` skill's callout section covers both. They do not count against "already current".

If no finding carries one of the upgrade kinds above, say the machine is already current and stop.

Walk the findings one at a time, in the order below, using each finding's own `fix` text as the starting point. `guidance-budget-overflow` is ordinary health, not an upgrade finding: do not ask the human about it here; the `driver` skill routes it to a `guidance-entry` item that narrows, consolidates or deprecates the crowding entries. If `lc doctor --json` shows a `kind` this skill does not list and it is not one of these health kinds, read its `message` and `fix` to the human and ask how to proceed - do not guess.

## 2. `config-key-blank` - ask, then set

The finding names the key and what it does. Explain it in a sentence, ask the human for the value, confirm it back, then run `lc config set <key> <value>`, which validates the value before writing it. Check it with `lc config get <key>` and `lc doctor`.

A running pool reloads the config file within a tick, so the new value applies without a restart. Four keys are the exception and need a restart: `poll-seconds`, `pool-upgrade-check-seconds`, `tick-failure-cap` and `spin-cap`. After setting one, `lc doctor` reports a restart is needed while the pool runs. If the edit is rejected (a blank or invalid value), the pool keeps its last good config and `lc doctor` reports that too, so `lc config` alone does not show whether the pool applied it.

For `trusted-authors` (the GitHub logins whose PR comments the pool acts on; blank, it acts on none) follow the `setup` skill's "Trusted authors" section: the human's own login, then teammates and review bots, each added with `lc config add trusted-authors <login>`.

A machine upgraded from before `review-bots` existed may have bots in `trusted-authors` that are not in `review-bots`; the engine then ignores their reviews unless they carry `/lc` at the start of a line. Run `lc config get trusted-authors` and `lc config get review-bots`, ask the human which trusted logins are review bots, and add each with `lc config add review-bots <login>`. Never decide that for them.

## Workflow config keys and failed hooks

A required key of a workflow's own config block is not an upgrade finding: `lc doctor` reports it as an ordinary `config` problem with no `kind`, naming the key and the block (`workflow-<origin>-<name>:`). Ask the human for the value and run `lc config set workflow-<origin>-<name>.<key> <value>`, as in section 2.

`lc workflow upgrade` runs the workflow's `upgrade` hook before it records the new SHA. If the hook fails, the origin stays at its old SHA and `lc workflow list` still shows the old pin. Read the command's output to see why: the output is the last 2000 characters of the hook's stdout and stderr, and the failure names the full run log to read for the rest. A hook that runs past `lifecycle-timeout-seconds` counts as failed. Fix the cause, then re-run `lc workflow upgrade`. A failed first `install` leaves the origin unregistered in the same way.

`large-change` steps read the specify skill's references from the installed plugin and park without them, so update the plugin before you upgrade the workflows origin.

## 3. `schedule-not-enabled` - choose the repo and name, then write the block

A built-in job, such as the retro audit, the material audit or the daily summary, now runs as a scheduled workflow, and none is enabled for this machine. Ask two separate things. First, which registered project (`lc project list`) the work runs in: that `project:` picks the repo and the default shortcode. Second, show the bundle's suggested `name` from `lc schedule list` (its last column), which is the project the filed items show; the human may keep it or override it with a `name:` line of lowercase letters, digits and hyphens. Never treat one as the other. Show the suggested cron and guard from `lc schedule list`, and let the human adjust them. Confirm the result back, then write the `schedule-<id>` block with `lc config set schedule-<id>.<key> <value>` for each key the finding's `fix` shows, and check it with `lc schedule list` and `lc doctor`. The block needs a `shortcode:` line when its project has no shortcode of its own; the seeded `guidance` blocks carry one (`AUD`, `SUM`). A `guard` that takes parameters writes them as indented lines, for example `guard: pending-reflections` with `min: <n>`; a suggested schedule's guard may need parameters you set the same way (`bump-engine-pin`'s guard needs `repo`), or it warns every firing and files nothing. A workflow already enabled under any id counts as enabled, so never add a second block for it. Also list any `off - bundle suggestion` rows in `lc schedule list` (a workflow's suggested schedule, not enabled in config) and offer each to the human; never enable one unasked.

## 4. `config-key-obsolete` - read it back, then delete the line

The engine no longer reads this key. Read the key and its value back to the human, say it has no effect, and on their yes run `lc config unset <key>`. Check with `lc config get <key>` and `lc doctor`.

## 5. `guidance-conventions-outdated` - file a guidance-entry item

The guidance repo's `CONVENTIONS.md` records an older conventions version than the engine ships. Do not hand-make a guidance PR: the update is filed as a `guidance-entry` item (section 7) and the pipeline opens the PR. Find the repo with `lc guidance-dir`. The brief says to bring `CONVENTIONS.md` to the engine's current conventions; it cites `lc guidance-conventions` as the source of the current conventions text. One item may carry both this update and the backfill in section 6.

## 6. `guidance-entries-nonconforming` - file a backfill

The finding counts the entries on the guidance repo's default branch that fail the current conventions (for example no `purpose`, `when` or `why`) and names the first few. Several entries are one backfill, not one item each. When both findings are present, file one item that carries the conventions update and then the backfill, so the backfill is written against the current rules.

## 6a. `guidance-entry-reverted` - file a restore item

An entry is `draft` on the guidance repo's default branch but was `stable` in its last 200 commits, so it is no longer delivered to agents. Read the finding's `message` for the entry ids. The fix is a `guidance-entry` item (section 7) that restores `status: stable` on each named entry; merging its PR delivers them again. Do not edit the entry by hand.

## 6b. `guidance-shortcode-missing` - set the shortcode on the human's word

The `guidance` project is registered without an id shortcode, so `--project guidance` cannot mint ids. The fix is `lc project set guidance --shortcode <the configured guidance-shortcode>`; read the value with `lc config get guidance-shortcode` (seeded `GDN`). Ids cannot change once items exist under a shortcode, so run it only after the human says so, and show them the exact command first.

## 6c. `origin-behind` - upgrade the origin on the human's word

A workflow origin that tracks a ref has a remote sha that differs from the bundle pulled here. This is an optional available update, not a health problem: `lc doctor --json` lists it under the separate `updates` key, never under a category, and it never makes the machine unhealthy. The message reads `<origin>: behind <ref> - pulled <sha>, remote <sha>`, and the `fix` is `lc workflow upgrade <origin>`. Read it back, and say the upgrade also repins in-flight items onto the new bundle. Run it only after the human says so, then check `lc doctor`. An origin registered without a ref is never reported behind.

`lc workflow upgrade` can be refused when a PR-carrying phase's stages declare no `principal-output` or disagree on it. A personal origin then needs a workflow-authoring fix (see `author-workflow`) before it can upgrade; do not retry the command.

## 7. Filing the item

A conventions update or data backfill is filed as an item, never done by hand in the repo. Follow the `driver` skill's filing rules: `lc search` for a duplicate first, then `lc new item "<title>" --workflow lightcycle/guidance-entry --repo guidance --project guidance --description "<brief>"`. `--repo guidance` is the built-in repo name `lc project list` shows, and `--project guidance` mints `GDN-` ids. Confirm the workflow origin with `lc workflow list`. The brief names the failing files and what each is missing, and the conventions update when section 5 applies. Agree the workflow and whether to activate it now with the human before filing.

## 8. Confirm

Once the human has done or deferred each finding, re-run `lc doctor --json`. A config value clears at once; a PR or backfill item clears only after it merges, so say which findings remain and why. Success means no finding with an upgrade kind is left, or the remaining ones are named as waiting on a PR or item. Finish by pointing at `driver` to continue working.

## Boundary

This skill brings an existing machine current; first-time onboarding (prerequisites, directories, registering repos, starting the pool) is `setup`. It does not drive items through the pipeline - that is `driver` - and it does not fix ordinary `lc doctor` health problems.
