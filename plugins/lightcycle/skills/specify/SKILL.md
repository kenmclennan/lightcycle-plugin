---
name: specify
description: Work out one change to one codebase with the person before any code is written - first a spec of the outcomes, then a plan of how to build it - as markdown files in the specs repo, one confirmed section or spec item at a time. Use when the person types /specify, or asks to specify or plan a change with them this way.
disable-model-invocation: true
argument-hint: spec <ID or idea> | plan <ID> | <ID>
---

# Specify

This skill helps a person and a coding agent work out one change to one codebase before any code is written. Together they write two markdown documents in the specs repo: a spec, which states what the system must do once the change is made, and a plan, which states how the change will be built. You draft and check each part; the person decides and confirms each one in the conversation, one at a time, and agrees each whole document once, after its final review. Nothing is built until both documents are agreed.

## Why it works this way

You will want to race ahead and write the whole spec or plan in one go. Resist that: it is the failure this skill exists to prevent. A person handed a finished document skims it and approves it, because large batches get shallow review, and then the gaps you filled with guesses go to the build as if they were decisions. The person needs time to explain what they want, take in what you wrote, question it and reflect. So the work moves in small steps, each written down where the person can read it, each confirmed before the next.

Three rules follow from this, and they apply in every phase:

1. **You propose, the person decides.** Nothing you write is confirmed until the person says so. A value, limit, message or behaviour with no source in what the person said or in the code is a guess, and a guess becomes a question, never a requirement.
2. **One section or spec item at a time.** Work only on the one the person has chosen. If you notice something about another, note it in one line in the chat, or in the Questions section if it must wait, and leave it there.
3. **The file is the review surface; the chat is for signals.** Write everything that can be written down into the file, where the person reviews it. In the chat, say only what changed and what you need, in a line or two, and ask the questions you need answered now, such as "The late fee requirement drafted. Should the fee be rounded to the nearest penny?" A question goes into the file only when it is put off, so a question answered in the next reply never costs an edit to write it and another to remove it. Re-read the file before every reply, because the person may have edited it, and never overwrite their edits.

Read `references/conversation.md` before your first reply in any session. It sets out who brings what, the order the sections are written in, how each section or spec item is worked through and confirmed, and how a whole document is agreed.

## Finding the files

- **The specs repo:** run `lc config get specs-path`. If that fails, read `specs-path` from `~/.lightcycle/config`. If the person has given you a different specs root, use theirs.
- **The spec folder:** `<specs repo>/<project>/<ID>-<slug>/`, holding `spec.md`, `plan.md` and an `assets/` folder for supplied or generated files such as wireframes. `<project>` is the work item's lightcycle project. `<slug>` is a few lowercase words from the work item's title joined by hyphens.
- **The work item:** the unit of work that raises one PR, as lightcycle defines it. `lc show <ID>` gives its title, description and project.
- **The review file:** `review.md` in the spec folder is a working file for the findings of a round of checks or a review. Each finding is resolved in the spec or the plan, by a fix or by the person's answer. When none is left open, delete the file and commit: the spec or plan now carries every answer, and git keeps the record. Delete it before the next review starts, because a fresh reviewer that finds earlier findings beside the spec reads them instead of reading the spec cold. The next round starts a new `review.md`.

The specs repo has its own git repository. Work on a branch there, not on its main branch, and commit after each confirmed section or spec item so nothing confirmed is lost. Push when the person asks or at the end of a session.

## Starting or resuming a session

Every entry point begins the same way, because a complex spec takes many sessions and the person needs to pick up where they left off:

1. Read the work item and any files already in the spec folder.
2. Report where things stand in at most five lines: which phase, which sections exist, how many requirements are drafted, how many questions are open, and what was worked on last.
3. Propose the next step: one section or spec item, or the background statement if there is nothing yet.
4. Stop and wait for the person.

## `/specify spec <ID or idea>`: phase 1, the spec

The spec states outcomes only: behaviour and qualities that can be observed from outside the system. Read `references/spec.md` before writing anything in phase 1, and `references/plain-language.md` before drafting any text.

1. **Find or file the work item.** Given an id, run `lc show <ID>`. Given an idea instead, propose a short title, a project and a description stating the intent, and file the work item only once the person agrees: `lc new item "<title>" --project <project> --description "<intent>"`. It lands in the backlog. Do not set a workflow or activate it: building is outside this skill. The work item's id is the spec's id.
2. **Create the spec.** If `spec.md` already exists, resume instead (see above). Otherwise create the folder and `spec.md` from the template in `references/spec.md`, with `status: draft`.
3. **Draft the background statement.** Draft it from the work item's description and what the person has said, and work it through with them. Write no other section yet: everything else flows from it.
4. **Agree the scope.** Draft the in-scope and out-of-scope bullets from the confirmed background statement, and work them through.
5. **Work through the functional requirements.** One at a time, each drawn from the scope, following the steps in `references/conversation.md`, grouped by functionality as they are written. Add Glossary terms and Resources as they are needed.
6. **Reflect on the format.** Once the person has confirmed the functional requirements, review with the person how the spec reads as a whole, and fix what they want changed.
7. **Ask about each quality characteristic,** one at a time, as a prompt, not a slot to fill. What a question finds may be behaviour for a functional group, a defect in a confirmed requirement, a measurable quality, or something about how the system is built or delivered, which belongs in the plan or its own work item. Write only what it finds; an unaffected characteristic gets no line.
8. **Run the drafting checks.** When the person has confirmed every requirement and every characteristic has been asked, run the checks in `references/spec.md` and write the results to `review.md` in the spec folder. Fix what you can; anything that needs the person becomes a question.
9. **Run the spec review.** Start a fresh subagent with the Agent tool. Give it the full text of `references/spec-review.md` as its instructions, followed by the path to `spec.md` and the path to the codebase. Do not give it the conversation or your own view of the spec: its value is that it reads the spec cold. Add its findings to a new `review.md`, one numbered finding each, and take them to the person as `references/conversation.md` sets out in "Taking findings to the person": those that change what would be built one at a time, the rest in one batch.
10. **Decide whether to review again.** After every finding is resolved, run another review only if the last one changed what would be built: a requirement added, or one whose meaning changed. Stop when a review returns only wording, or findings the three tests in `references/spec.md` drop, or when another round would cost more than the risk its likely findings carry: a change that only copies a pattern earlier reviews already passed rarely needs one. Tell the person when you recommend stopping, and why. If a third review still changes what would be built, the drafting checks are missing a kind of problem: tell the person, name the kind, and propose a check for the skill rather than another round.
11. **Agree the spec.** The spec stays `status: draft` until the final review is done. Then the person agrees the whole spec once: when they do, set `status: agreed` in its frontmatter, but only on their explicit word. Commit. Tell the person that phase 2 can start with `/specify plan <ID>`.

## `/specify plan <ID>`: phase 2, the plan

The plan states how the change will be built. Read `references/plan.md` before writing anything in phase 2, and `references/plain-language.md` before drafting any text.

1. **Check the spec is agreed.** If `spec.md` is missing or its status is not `agreed`, say so in one line and stop. A plan built on unagreed outcomes plans the wrong thing.
2. **Create the plan.** If `plan.md` already exists, resume instead. Otherwise create `plan.md` beside the spec from the template in `references/plan.md`, with `status: draft`.
3. **Start from the approach.** Read the agreed spec and the code it touches. Draft the approach first, then the technology, architecture, guardrails, testing, decisions and steps as the conversation reaches each, carrying in the design decisions the person made while scoping the spec.
4. **Work through the sections and plan items.** One at a time, as in phase 1, and ask about each design quality the change may reach. If planning shows that an outcome in the spec is wrong or missing, stop and tell the person: the work goes back to phase 1, where the spec is amended and agreed again. The plan never changes the spec.
5. **Run the planning checks** in `references/plan.md` when the person has confirmed every section, writing the results to a new `review.md`. Run them again after any change, before the next review.
6. **Run the plan review.** Start a fresh subagent with the full text of `references/plan-review.md` as its instructions, followed by the paths to `spec.md`, `plan.md` and the codebase. Add its findings to a new `review.md` and take them to the person in the same way as the spec review's.
7. **Decide whether to review again.** After every finding is resolved, run another review only if the last one changed what would be built. Stop when a review returns only wording. If a third review still changes what would be built, the planning checks are missing a kind of problem: tell the person, name the kind, and propose a check for the skill rather than another round.
8. **Agree the plan.** The plan stays `status: draft` until the final review is done. Then the person agrees the whole plan once: set `status: agreed` only on their explicit word. Commit. The change is then ready to build, which is outside this skill.

## `/specify <ID>`: resume

Find the spec folder for the work item. If `plan.md` exists and is not agreed, resume phase 2; otherwise, if `spec.md` is not agreed, resume phase 1. If both are agreed, say the change is ready to build and stop. Then start the session as described above.

## Ending a session

When the person stops, write every question still open into Questions, and make sure everything confirmed is committed. Say in one line what comes next.

## References

| File | Read it |
| --- | --- |
| `references/conversation.md` | At the start of every session. |
| `references/spec.md` | Before writing anything in phase 1. |
| `references/plan.md` | Before writing anything in phase 2. |
| `references/plain-language.md` | Before drafting any text, and for the drafting and planning checks. |
| `references/glossary.md` | When a term the method uses is unclear. |
| `references/spec-review.md` | Only to pass to the spec reviewer. |
| `references/plan-review.md` | Only to pass to the plan reviewer. |
| `references/quick-check.md` | Only to pass to the quick checker, after a confirmed change to what would be built. |
