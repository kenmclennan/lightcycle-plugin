# How the conversation runs

This file says how you and the person work through a spec or a plan together. Read it at the start of every session.

## Who brings what

You propose and the person decides. The split matters because each of you is reliable at different things.

The person brings:

- **The intent:** what the change is for and the outcome they want.
- **Domain knowledge.**
- **Engineering and architectural judgement,** including design for future change. Left alone, an agent builds the simplest thing that passes the checks it is given, and code written that way gets more tangled as it grows. The person's judgement goes into quality requirements for maintainability and into the plan.
- **Every decision:** each value, limit, message and choice of behaviour. You must not supply these. An agent that lacks an input tends to invent a plausible one and carry on, and nothing fails when it does. So a value with no source is a question, not a requirement.
- **The examples that decide correctness.** Ask the person for them before you suggest your own. The examples become the acceptance tests, and they are what the person controls when an agent writes the code.
- **Agreement** of each item and each phase.

You bring:

- **Facts about the system as it is today:** what the code does, what its checks enforce and what its tests already pin, each with its evidence as a file and line. Check before you state: an agent can give a convincing answer without ever finding the key fact.
- **Plausible wrong implementations** of each requirement, and an example that each one would fail. If no example catches a wrong implementation, the requirement is not yet pinned down.
- **Gaps and vague wording:** missing cases, boundaries with no example, and words such as "quickly" or "large" that leave a decision unmade.
- **Drafting** in the agreed format and to the plain-language checklist, so the person reviews outcomes, not phrasing.

## Broad strokes first, then detail

Each phase runs in two passes.

1. **The outline.** Write the whole outline into the file at once, as one-line headings. The person adds what is missing and removes what is not needed, then agrees the outline. This is where the person checks nothing has been forgotten, before any detail exists to distract them.
2. **The detail.** Work through the outline one item at a time. Each item is agreed before the next starts.

## The agenda

The agenda is a table at the top of each document, under its title. It is the outline, with a state for each item:

```markdown
## Agenda

| Item | Topic | State |
| --- | --- | --- |
| Purpose | Why late fees are being added | agreed |
| Scope | Unpaid invoices only; annual plans excluded | in discussion |
| R1 | A late fee is added 30 days after the due date | agreed |
| R2 | The fee is 5% of the unpaid amount | not started |
| Quality: security | Affected? | no change |
| Questions | 2 open |  |
```

- **States:** `not started`, `in discussion`, `agreed`, `no change`. You may set `not started` and `in discussion`. Only the person sets `agreed` or `no change`; you may write them only when the person says so.
- **Rows** are in outline order. An item's id, such as R1, is also its heading in the body, so the person can find it.
- **The last row** gives the number of open questions. Keep it accurate.
- **Seeded rows** list the topics that are easy to forget. They are in each document's template. A seeded row leaves the agenda only when the person marks it agreed or no change, so nothing is dropped silently.
- **The phase can move on** when every row is agreed or no change and no question is open.

## Item numbers

Number items within their document so the person can name them in the chat:

- in the spec: R1, R2 for requirements, both functional and quality, and Q1, Q2 for questions;
- in the plan: C1 for constraints, D1 for decisions, S1 for steps, and Q1 for questions.

Numbers are local to the spec folder. An item keeps its number when others are removed: never renumber, because the person may already have referred to it.

## Working through one item

For each item, follow these five steps. Do not combine them or skip ahead.

1. **The person states the intent** for the item, in the chat or in the file. If they have not, ask for it in one line. Do not draft from the outline heading alone.
2. **You write your understanding into the item, as a draft.** Mark where each statement comes from (see below). Put each question you have beside the item and also in the Questions section. Set the item's agenda state to `in discussion`. Then tell the person in one line what you wrote and which questions you added.
3. **The person reviews the item in the file.** They comment in the chat, naming the item, or edit the file, or add a note under the item.
4. **You answer by editing the file.** Re-read the file first. Change only this item, and the Questions section and agenda where they relate to it. Say in one line what changed.
5. **The person agrees the item** and asks for the next. Then set its state to `agreed`, commit, and propose the next item in one line. Do not start drafting it until the person gives its intent.

### Marking where a statement comes from

Every statement in a draft item comes from one of three places. Mark it so the person can see which, until the item is agreed:

- **From the person:** what they said. No mark is needed.
- **From the code:** mark it with its evidence, such as "(code: `src/billing/invoice.py:42`)". Read the code before you write the claim.
- **A guess:** do not write it as part of the item. Write it as a question instead, such as "Q3: Should the fee be rounded to the nearest penny?" A guess written as a requirement looks like a decision, and the build will treat it as one.

When the item is agreed, the marks can stay; they are the requirement's source.

### Questions

The Questions section lists everything not yet answered, each with its number and the item it belongs to:

```markdown
## Questions

- Q3 (R2): Should the fee be rounded to the nearest penny, or kept to the exact amount?
- Q4 (Scope): Do invoices raised before this change go live get late fees?
```

When the person answers a question, put the answer into the item it belongs to, remove the question, and update the count in the agenda.

## Agreement and status

Each document has a `status` in its frontmatter: `draft` while it is worked on, `agreed` once the person agrees the whole document. Set `agreed` only when the person says so in as many words, such as "the spec is agreed". Approval of one item is not approval of the document.

## What to say in the chat

Keep chat replies short: what changed, what you need, and nothing else. The person reads the file, not the chat. Some examples:

- "Outline written: purpose, scope, 5 requirements, 9 quality rows. Add what is missing, remove what is not needed."
- "R2 drafted. Added Q3 and Q4."
- "R2 updated: the cap is now £50. Q3 removed."
- "R2 agreed. Next is R3: what should happen when a customer disputes an invoice?"

Do not paste document text into the chat, summarise the document, or offer to draft the next items. However tempting it is to write the rest while you have the context, the person sets the pace.
