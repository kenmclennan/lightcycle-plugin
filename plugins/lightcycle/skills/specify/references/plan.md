# The plan

This file says what goes in a plan, how it is written, the template, and the checks you run before the plan review. Read it before writing anything in phase 2.

## What a plan is for

The spec says what the system must do, seen from outside, and many builds would pass its examples: some easy to change later, some tangled. An agent left to choose builds the simplest thing that passes its checks, making each design choice silently as it goes. The plan is where the person's engineering judgement enters before code is written. It:

- confirms the choices that are costly to reverse, or that a reasonable engineer could make differently;
- gives the build something to be reviewed against beyond the tests;
- sets the order of the work.

It is written for the agent that will build the change and for the person, who checks that this is the right design and that it leaves the system easy to change. A small change may need no plan at all.

The plan never changes the spec. If planning shows that an outcome in the spec is wrong or missing, stop and tell the person: the work goes back to phase 1, where the spec is amended and agreed again before planning continues.

## How it is written

- **Never restate the spec.** Its outcomes, its external interface and its examples are already agreed, and its examples are the acceptance tests. Point to a requirement by its heading where the design depends on it.
- **Leave out what the build would do anyway.** For each line, ask whether removing it would change what gets built. If it would not, remove it.
- **The sections are prompts, not slots.** Leave out a section with nothing to say; never fill one to match the template.
- **Start from the codebase as it is.** Follow its conventions and existing design. Where the plan departs from one, say so and why. In a new repository, start from the person's conventions in their other projects and any template the project starts from, and write them as this codebase's own: the plan never names the project they came from, since a reader of this plan cannot see it.
- **Bullets over paragraphs,** wherever they carry the same information.

## Structure

A plan has these sections, written in this order as the conversation reaches each, never as headings ahead of it.

1. **Approach:** a lead-in for the reader. Its first sentence says what the plan is for and links the spec of the change it builds, naming the change in a few words; then a few lines on the overall shape of what is built.
2. **Technology:** the stack, and the libraries and packages the build pulls in, with versions where they matter. A first plan for a codebase sets it out; a later plan lists only what it adds or changes.
3. **Architecture,** each part only where the change reaches it:
   - **Domain model:** the central types, each named for what it is, what each owns, its business rules and operations, and the interfaces it needs to store and load them, which in a hexagonal codebase are its repository ports, the only ports the domain holds. Its types and operations are named with the spec's glossary terms, and any new term goes into the product's glossary.
   - **Code structure:** the parts of the code, which may depend on which, and the one place each behaviour the spec reaches through several entry points is built.
   - **Data model:** what is stored, in what form, and how it is read and written.
   - **Internal interfaces:** the interfaces between the parts of the code, such as the application layer's ports in a hexagonal codebase, and any library API the change adds. The external interface is in the spec.
   - **Design qualities:** how the design handles each design quality the change reaches (SWEBOK V4, Software Design, section 3): concurrency; control and event handling; data persistence; distribution of components; errors, exceptions and fault tolerance; integration and interoperability; assurance, security and safety; variability. One line each; leave out the ones the change does not reach.
4. **Guardrails:** the checks that hold the architecture in place, such as dependency rules, each with what it enforces and how it runs.
5. **Testing:** how the acceptance tests reach the system, what is tested below them, and how CI runs. Edge cases outside the spec's examples are covered here by property tests, fuzz targets and fault injection, never listed as cases in the design:
   - **Properties:** the invariants the spec states, such as a late fee never exceeding its cap, or a payment that changes nothing leaving the invoice as it was.
   - **Fuzz targets:** each reader of stored or input data, which for any input gives a value or a refusal, never a crash.
   - **Fault injection:** each adapter that does I/O, such as a database that refuses a connection or a payment provider that times out.
6. **Decisions:** only decisions that are hard to reverse and have significant implications, each with the alternatives considered. Smaller choices are stated in the section they belong to, or left to the build.
7. **Steps:** the phases of development, in order.
8. **Questions:** every question put off to be answered later, never seeded up front. The build cannot start until this is empty.

Write a diagram only where a picture says something a list cannot, in Mermaid inside the markdown so a diff shows what changed.

Before writing about the existing code, read it. Every claim about it carries its file and line, and you check it before you write it.

## The Architecture section

1. **Follow the codebase's own structure.** Organise the section the way the codebase is organised: by layer, by subdomain, or by subdomain then layer. Within each, group by the codebase's own kinds of building block: the tactical types of domain-driven design (aggregates, entities, value objects, domain services, repositories) where it uses them, otherwise whatever it has, such as modules, handlers or models.
2. **List only what the change touches.** Mark each entry new, changed or removed. For a changed one, say what changes, not what it already is. A rename is an entry of its own.
3. **Name, then intent.** Each entry is the name, then what is wanted from it, with the requirement that drives it where there is one.
4. **A new codebase is the special case.** Everything is new and the structure itself is being set, so the section describes it in full, and every entry is new without saying so.

A change that lets a clerk waive a late fee, in a codebase built by layer with domain-driven design:

```markdown
**Domain**

- Aggregates: `Invoice` (changed): waives a late fee, keeping a record that it was charged, and refuses to waive a fee on a paid invoice (A late fee on a paid invoice cannot be waived).
- Value objects: `Waiver` (new): the fee waived, who waived it and why.

**Application**

- `WaiveLateFee` (new).

**Infrastructure**

- `PostgresInvoiceRepository` (changed): stores each waiver beside the fee it waives.
```

## Decisions

A decision earns its place only when it is hard to reverse and has significant implications, such as the language a service is written in or the format of a stored record. For each one:

```markdown
### D1 Store the late fee as a separate invoice line

- **Decision:** add the fee as its own line on the invoice, not by changing the invoice total.
- **Alternatives considered:** adjusting the total in place, rejected because the original amount would be lost; a separate fees table, rejected as one more store to keep consistent.
- **Assumes:** invoices can carry lines added after they are raised (code: `src/billing/invoice.py:88`).
```

The rejected options are recorded so the decision can be reopened if what it assumes changes.

## Steps

The steps are the phases of development, giving the build its direction, not lists of changes to make. Each step names the requirements it completes, meaning those whose last example passes in it, and what it proves when it is done. A requirement's examples often lean on other requirements, such as an example that reads an invoice back through a statement, so map each example to the step that can first pass it, and name the requirement in the step where its last one does. Where a step needs part of a later requirement to pass its own examples, its text names that part, such as the statement of a new invoice, so the build has it in scope:

```markdown
### S1 Walking skeleton

Raising an invoice and reading it back through the API, end to end, with the guardrails and CI in place. Completes "An invoice is raised for each customer each month" and "An invoice's number is never reused".
```

The build takes each step as one pass: an agent builds every requirement the step names, committing as each one's tests pass, and a fresh reviewer then reads the whole step. Every pass costs an agent that starts cold and reads the spec and plan again, so a plan uses as few steps as it can. Decide them with these questions, in order, so that anyone planning the same change reaches the same steps:

1. **Start from one step.**
2. **Does the change build structure the rest will depend on,** such as a new repository or package, a new boundary between parts, or new test drivers or guardrails? Then a first step holds that structure and the thinnest slice of requirements that proves it end to end, so a review catches a mistake in it before anything is built on it.
3. **Has a build shown a step to be too big,** with a pass that ran out of context or was rejected again and again for its size? Only then split it further, where the evidence shows.

Never split by requirement, feature group, layer or plan section for its own sake. So a change has one step or two, and a third needs evidence. Order the steps so the first proves the whole path works, and the first test of the first step fails on the system as it is today.

## Template

Create `plan.md` from this template, adding each section's heading when the conversation reaches it:

```markdown
---
item: <ID>
status: draft
---

# <ID> <title>: plan

## Approach

This plan says how the change in the [<ID> spec](spec.md) will be built: <the change in a few words>.
```

## The planning checks

Run these when the person has confirmed every section, before the plan review, and again after any change, before the next review. Write the results to `review.md` under a heading "Planning checks", one line per check with its result and evidence. Where a check fails, fix it if the fix needs no decision; otherwise add a question for the person.

1. **Every requirement is completed.** Each requirement in the spec is named by exactly one step, the one where its last example passes, and each of its examples can pass by the end of that step.
2. **Nothing restates the spec, and nothing is there the build would do anyway.** Apply the removal test to each line.
3. **It follows the codebase.** Each departure from the codebase's conventions or design says so and why.
4. **Every guardrail runs in CI.**
5. **Property tests, fuzz targets and fault injection cover the edges.** The Testing section names a property for each invariant the spec states, a fuzz target for each reader of stored or input data, and fault injection for each adapter that does I/O. No edge case outside the examples is listed in the design instead.
6. **Each recorded decision earns its place:** hard to reverse, with significant implications, and its alternatives given.
7. **The design qualities were asked.** Each one the change reaches is covered.
8. **Each behaviour is built once.** Where the spec reaches one behaviour through several entry points, such as two endpoints that refuse the same negative amount, a check at entry and again at validation, or one business rule carried out by several channels, the code structure names the one place it is built, and a guardrail keeps it that way. Two implementations of one rule drift apart.
9. **As few steps as the questions in Steps allow.** One step, or two when the first holds structure the rest depends on; any more cite a build that showed a step too big.
10. **The first step fails today.** Name the code that shows its first test would fail on the system as it is.
11. **Claims about the code are true.** Every file, interface and behaviour the plan describes exists as described, checked by you.
12. **It fits one pull request.** If the steps show the change is too big for one, tell the person: it should be split into a sequence of specs.
13. **Plain language.** The plan passes the checklist in `plain-language.md`.
14. **No open questions.** The Questions section is empty.
