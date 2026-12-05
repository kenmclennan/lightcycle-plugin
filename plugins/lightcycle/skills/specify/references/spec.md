# The spec

This file says what goes in a spec, how each part is written, the template, and the checks you run before the spec review. Read it before writing anything in phase 1.

## What a spec is

A spec describes one change to one codebase: what it adds to, changes in or removes from the system's behaviour. It states outcomes only, meaning behaviour and qualities that can be seen from outside the system. Once the change is built, its requirements live on as acceptance tests, which are the complete record of how the system behaves. The spec is the record of one change, not of the whole system.

One spec is one change, released as one pull request. A change that cannot go out in one pull request, such as a migration that renames a table and needs backwards compatibility, is a sequence of specs, each naming the ones it follows in its Scope.

## What belongs in the spec and what belongs in the plan

Ask: can it be checked through the system's interfaces without knowing how the system is built? If it can, it is an outcome and belongs in the spec. If it cannot, it belongs in the plan.

- **In the spec:** what a user or calling system sees and can rely on, including the contract of a public API, the data a user sees kept, and measurable qualities such as response time.
- **In the plan:** technology choices, internal APIs, database schemas, migrations, the parts of the code a change touches, and design decisions, including architectural ones the person imposes.

A second test, from SWEBOK: a functional requirement would still be needed on a computer with infinite speed, unlimited memory and no failures. Anything else constrains the technology, and goes in the plan.

## Structure

A spec has an agenda and six sections. A section with nothing in it is either left out or kept with the words "No change", so a small change gets a short spec.

1. **Purpose:** what the change is for and the outcome wanted, in a few sentences.
2. **Scope:** what the change covers and what it leaves out, and the specs it depends on or follows when it is part of a sequence.
3. **Definitions:** the domain terms the requirements use, each with one meaning. Define a term here only if a reader could take it more than one way, or if the change introduces it.
4. **Functional requirements:** behaviour the system must show.
5. **Quality requirements:** levels of quality the system must show, each measurable, each classified by an ISO/IEC 25010 characteristic.
6. **Questions:** everything not yet answered. Phase 2 cannot start until this is empty.

## Writing a requirement

Each requirement is one sentence in one of the five EARS patterns, with its rationale, its source and its examples.

### The five EARS patterns

EARS (Easy Approach to Requirements Syntax) keeps requirements in plain English but gives each the same skeleton, so a missing trigger or an untestable response stands out. The general form is: While `<precondition>`, when `<trigger>`, the `<system>` shall `<response>`. Which clauses are present decides the pattern:

| Pattern | Form | Example |
| --- | --- | --- |
| Ubiquitous | The `<system>` shall `<response>`. | The invoice service shall record every late fee in the general ledger. |
| Event-driven | When `<trigger>`, the `<system>` shall `<response>`. | When an invoice is unpaid 30 days after its due date, the invoice service shall add a late fee to it. |
| State-driven | While `<state>`, the `<system>` shall `<response>`. | While an invoice is disputed, the invoice service shall not add late fees to it. |
| Unwanted behaviour | If `<unwanted condition>`, then the `<system>` shall `<response>`. | If the payment provider is unavailable, then the invoice service shall retry the charge 3 times, 1 minute apart. |
| Optional feature | Where `<feature is included>`, the `<system>` shall `<response>`. | Where the account has email reminders enabled, the invoice service shall email the customer when a late fee is added. |

Rules for the sentence:

- Use "shall" for the response, and nothing weaker. "Should", "could" and "may" leave it unclear whether the behaviour is required.
- Name a part of the system a user or caller can see as the subject, not an internal class.
- Write a value a test can check: "30 days", "HTTP 401", "within 2 seconds". Never "soon", "large", "fast" or "as appropriate".
- One requirement, one decision. A sentence that joins two responses with "and" often holds two requirements; split it if the responses could change independently.

### Rationale and source

Under the sentence, write:

- **Rationale:** why the requirement matters, in one or two sentences.
- **Source:** where it comes from: the person, by name if they gave one, or the code with its file and line, or a document with its path.

### Examples

Every requirement has examples, and every example belongs to exactly one requirement. Examples sit directly under their requirement and are never moved elsewhere, because a requirement and its examples are checked together.

- Use a **table** when the cases differ only in their values:

  ```markdown
  | Days overdue | Unpaid amount | Late fee |
  | ------------ | ------------- | -------- |
  | 29           | £200.00       | £0.00    |
  | 30           | £200.00       | £10.00   |
  | 30           | £1,500.00     | £50.00   |
  ```

- Use **Gherkin scenarios** when the cases differ in what happens in what order:

  ```gherkin
  Scenario: A disputed invoice gets no late fee
    Given an invoice is 45 days overdue
    And the customer has disputed it
    When the nightly fee run happens
    Then the invoice has no late fee
  ```

Choose examples that would catch a wrong implementation. Include the boundaries (29 and 30 days, not 10 and 60), the cases where behaviour changes, and at least one case that fails on the system as it is today. For each requirement, think of the plausible wrong ways to build it, such as an off-by-one on the day count or a cap applied before the percentage, and make sure an example would fail each one.

### A complete requirement

```markdown
### R2 The late fee is 5% of the unpaid amount, capped at £50

When the invoice service adds a late fee to an invoice, the invoice service shall set the fee to 5% of the unpaid amount, up to a maximum of £50.

- **Rationale:** a percentage keeps the fee in proportion to the debt; the cap keeps large invoices from attracting fees customers see as punitive.
- **Source:** the person.

| Unpaid amount | Late fee |
| ------------- | -------- |
| £200.00       | £10.00   |
| £1,000.00     | £50.00   |
| £1,500.00     | £50.00   |
```

## Quality requirements

A quality requirement states how well the system must do something, with a measure. It is written like a functional requirement: an EARS sentence with a value a test can check, a rationale, a source and examples where they help.

Each quality requirement names the ISO/IEC 25010:2023 characteristic it belongs to. The spec's agenda has one seeded row for each of the nine characteristics, so each one is asked about:

| Characteristic | Ask |
| --- | --- |
| Functional suitability | Is any behaviour complete, correct and appropriate beyond the functional requirements? |
| Performance efficiency | Does the change affect response time, throughput, capacity or resource use? |
| Compatibility | Does it have to coexist or exchange data with other systems? |
| Interaction capability | Does it change how people learn, operate or recover from errors in the system? (Formerly usability.) |
| Reliability | Does it affect availability, fault tolerance or recovery? |
| Security | Does it touch confidentiality, integrity, accountability or authentication? |
| Maintainability | Does it need to be easy to change, test or reuse in a particular way? |
| Flexibility | Does it need to adapt, scale, install or be replaced in a particular way? (Formerly portability.) |
| Safety | Could it cause harm, and does it need to fail safe? |

For each seeded row, ask the person whether the change affects that characteristic. If it does, write the quality requirement as an R-numbered item under Quality requirements and replace the row with it. If it does not, the person marks the row no change.

The characteristic names follow the arc42 quality model's account of ISO/IEC 25010:2023 (<https://quality.arc42.org/standards/iso-25010>).

## Template

Create `spec.md` from this template. Replace the angle-bracketed parts, and keep the nine quality rows.

```markdown
---
item: <ID>
status: draft
---

# <ID> <title>

## Agenda

| Item                            | Topic              | State       |
| ------------------------------- | ------------------ | ----------- |
| Purpose                         | <one line>         | not started |
| Scope                           | <one line>         | not started |
| R1                              | <one-line heading> | not started |
| Quality: functional suitability | Affected?          | not started |
| Quality: performance efficiency | Affected?          | not started |
| Quality: compatibility          | Affected?          | not started |
| Quality: interaction capability | Affected?          | not started |
| Quality: reliability            | Affected?          | not started |
| Quality: security               | Affected?          | not started |
| Quality: maintainability        | Affected?          | not started |
| Quality: flexibility            | Affected?          | not started |
| Quality: safety                 | Affected?          | not started |
| Questions                       | 0 open             |             |

## Purpose

<What the change is for and the outcome wanted.>

## Scope

<What the change covers, what it leaves out, and the specs it depends on or follows.>

## Definitions

<Each term and its one meaning, or "No change".>

## Functional requirements

### R1 <one-line heading>

<The EARS sentence, rationale, source and examples, once the item is worked on.>

## Quality requirements

<Quality requirements as R-numbered items, or "No change".>

## Questions

<Each open question with its number and the item it belongs to.>
```

Add a Definitions row to the agenda when the first term is needed.

## The drafting checks

Run these when every agenda row is agreed or no change, before the spec review. Write the results to `review.md` in the spec folder under a heading "Drafting checks", one line per check with its result and evidence. Where a check fails, fix it if the fix needs no decision; otherwise add a question for the person.

1. **Each requirement is well formed.** It follows one EARS pattern, uses "shall", can be read only one way, can be tested, states one decision, meets a need the person stated, and uses the person's vocabulary.
2. **Each requirement is complete.** It has a rationale, a source and examples.
3. **The examples catch wrong implementations.** For each requirement, list two or three plausible wrong implementations and the example each one fails. If one fails no example, add an example or a question.
4. **The change is visible today.** At least one example fails on the system as it is today. Name it, and the code that shows it would fail.
5. **Claims about the system are true.** Every statement about how the system works today has evidence you have checked, as a file and line.
6. **Nothing belongs in the plan.** No requirement names a technology, an internal design or a part of the code.
7. **Plain language.** The spec passes the checklist in `plain-language.md`.
8. **No open questions.** The Questions section is empty.
