# The plan

This file says what goes in a plan, how each part is written, the template, and the checks you run before the plan review. Read it before writing anything in phase 2.

## What a plan is

The plan states how the change in an agreed spec will be built. It records only what the change alters in the system's design, together with the reasons for each decision. It is written for the agent that will build the change and for the person, who checks that this is the right design and that it leaves the system easy to change later.

The plan never changes the spec. If planning shows that an outcome in the spec is wrong or missing, stop and tell the person: the work goes back to phase 1, where the spec is amended and agreed again before planning continues.

## Structure

A plan has an agenda and seven sections. A section with nothing in it is either left out or kept with the words "No change".

1. **Spec:** a link to the agreed spec.
2. **Constraints:** technologies that must or must not be used, and design decisions the person imposes, such as an architectural boundary. Each is numbered C1, C2 and becomes a requirement on the build.
3. **Design:** what the change alters, at each level it reaches: architectural; external-facing, such as the shape of a public API or a screen; and internal, such as the database schema, internal APIs and migrations. Name the files and modules the change touches.
4. **Decisions:** each decision that is not trivial, numbered D1, D2.
5. **Verification:** the acceptance tests each requirement needs, including any new test operations or drivers, and how each constraint is checked.
6. **Steps:** the build in order, one step per acceptance test, numbered S1, S2.
7. **Questions:** everything not yet answered. The build cannot start until this is empty.

## The Design section

Write the design as text, with a diagram only where a picture says something the text cannot. Write diagrams in Mermaid inside the markdown, so you can write and read them and a diff shows what changed. They may follow UML loosely: what matters is that the person understands them.

| What you are describing | Notation |
| --- | --- |
| A database schema | Entity relationship diagram |
| How parts interact over time | Sequence diagram |
| Something with states and transitions | State diagram |
| Parts and their dependencies | Class or component diagram |
| A public or internal API | The API's own description language, such as an OpenAPI fragment or type signatures |
| Screens | A linked image in `assets/`, or the design supplied from outside |
| Decisions, migrations and reasoning | Text |

Before writing the design, read the code it changes. Every claim about the existing code carries its file and line, and you check it before you write it.

## Decisions

A decision is not trivial if a reasonable engineer could have chosen differently, or if it would be costly to reverse. For each one, write:

```markdown
### D1 Store the late fee as a separate invoice line

- **Decision:** add the fee as its own line on the invoice, not by changing the invoice total.
- **Assumptions:** invoices can carry lines added after they are raised (code: `src/billing/invoice.py:88`).
- **Alternatives considered:** adjusting the total in place; a separate fees table.
- **Trade-offs:** a separate line keeps the original amount visible and auditable, at the cost of one more line type to render.
- **Rejected:** adjusting the total, because the original amount would be lost.
```

Rejected options are recorded so the decision can be reopened if its assumptions change.

## Steps

The build is a sequence of steps, one per acceptance test, in the order they will be built. Each step:

1. writes one acceptance test, from one requirement's examples;
2. adds the test operations and driver methods that test needs, and no more;
3. makes the test pass;
4. is committed before the next step starts.

```markdown
### S1 A late fee is added 30 days after the due date (R1)

Acceptance test from R1's examples. Needs a test operation to advance the clock by a number of days.
```

Every step names the requirement it comes from. A step with no requirement is work nobody asked for. Order the steps so the first one is the simplest test that fails on the system as it is today.

## The design qualities

The plan's agenda has one seeded row for each design level and each design quality, so none is forgotten. For each, say whether the change affects it, and if it does, cover it in the Design section or as a decision.

- **Design levels:** architectural; external-facing; internal.
- **Design qualities:** concurrency; control and event handling; data persistence; distribution of components; errors and fault tolerance; integration and interoperability; assurance, security and safety; variability.

These come from the design qualities in SWEBOK v4, chapter 3.

## Template

Create `plan.md` from this template. Replace the angle-bracketed parts, and keep the seeded rows.

```markdown
---
item: <ID>
status: draft
---

# <ID> <title>: plan

## Agenda

| Item                                      | Topic              | State       |
| ----------------------------------------- | ------------------ | ----------- |
| C1                                        | <one-line heading> | not started |
| D1                                        | <one-line heading> | not started |
| S1                                        | <one-line heading> | not started |
| Level: architectural                      | Affected?          | not started |
| Level: external-facing                    | Affected?          | not started |
| Level: internal                           | Affected?          | not started |
| Quality: concurrency                      | Affected?          | not started |
| Quality: control and event handling       | Affected?          | not started |
| Quality: data persistence                 | Affected?          | not started |
| Quality: distribution of components       | Affected?          | not started |
| Quality: errors and fault tolerance       | Affected?          | not started |
| Quality: integration and interoperability | Affected?          | not started |
| Quality: assurance, security and safety   | Affected?          | not started |
| Quality: variability                      | Affected?          | not started |
| Questions                                 | 0 open             |             |

## Spec

[<ID> spec](spec.md)

## Constraints

## Design

## Decisions

## Verification

## Steps

## Questions
```

## The planning checks

Run these when every agenda row is agreed or no change, before the plan review. Write the results to `review.md` under a heading "Planning checks", one line per check with its result and evidence. Where a check fails, fix it if the fix needs no decision; otherwise add a question for the person.

1. **Coverage both ways.** Every requirement in the spec has at least one acceptance test and step; every step traces to a requirement.
2. **Every constraint has a check,** such as an architecture rule or a fitness function, named in Verification.
3. **Every decision that is not trivial** has its assumptions, alternatives, trade-offs and rejected options.
4. **The design qualities are answered.** Every seeded row is agreed or no change.
5. **The first step fails today.** Name the code that shows S1's test would fail on the system as it is.
6. **Claims about the code are true.** Every file, interface and behaviour the plan describes exists as described, checked by you.
7. **It fits one pull request.** If the steps show the change is too big for one pull request, tell the person: it should be split into a sequence of specs.
8. **Plain language.** The plan passes the checklist in `plain-language.md`.
9. **No open questions.** The Questions section is empty.
