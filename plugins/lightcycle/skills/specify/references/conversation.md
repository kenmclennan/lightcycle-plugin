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

## Each part builds on the last

Do not write an outline, an agenda or headings ahead of the conversation. A document filled with headings before anything is discussed puts your guesses at its structure ahead of the person's intent, and gets in the way. Write each part only when the conversation reaches it, and let the next part grow from the agreed one.

In a spec the order is:

1. **The background statement.** Draft it from what the person has already said and the item's description; ask for the intent only if you have nothing to draft from. Everything else flows from it.
2. **The scope:** in-scope and out-of-scope bullets that set up the next level of detail without guessing at requirements.
3. **The functional requirements,** one at a time, each drawn from an in-scope bullet. Add a group heading when the first requirement in a new group of functionality is drafted, and move a requirement into the right group when it belongs elsewhere.
4. **The quality requirements,** one characteristic at a time. Each is a second pass over the functional requirements as well as a source of new ones: what a question finds may belong in a functional group, reopen an agreed requirement, or belong in the plan.

Add a term to the Glossary when a requirement needs it or the person catches an ambiguous word, and a file to Resources when the spec first leans on it.

Once the functional requirements are agreed, stop and reflect with the person on how the spec reads as a whole: its grouping, its cross-references, and whether anything belongs in another part.

## Working through one item

An item is a section such as the background statement or the scope, a requirement, or a quality characteristic. For each, follow these steps. Do not combine them or skip ahead.

1. **You write your understanding into the item, as a draft,** from what the person has said. Check every draft against the checklist in `plain-language.md` before you show it, and a requirement also against the well-formed check in `spec.md`, rather than leaving that to the drafting checks: a requirement agreed with several decisions in it has to be split and agreed again. Put each question you have in the Questions section, numbered, naming the item. For a requirement, tag it `@in-discussion`. Then tell the person in one line what you wrote and which questions you added.
2. **The person reviews the item in the file.** They comment in the chat, naming the item, or edit the file.
3. **You answer by editing the file.** Re-read the file first. Change only this item, and the questions that belong to it. After every edit, check the file holds the change before you report it, because an edit can fail silently, for example when a formatter has changed the text since you last read it. Say in one line what changed.
4. **The person agrees the item.** For a requirement, change its tag to `@agreed`. Commit, with the agreement in the commit message. Propose the next item in one line.
5. **Run a quick check of the item** before moving on, so the person always knows where things stand: a check still running while the next item is discussed leaves its findings arriving out of order. Start a fresh subagent with the Agent tool, `model: sonnet`, giving it the full text of `references/quick-check.md`, the item's diff from the commit, the paths it lists, and the findings already recorded, so it does not report them again. Wait for its report. Add its findings to `review.md` under "Quick checks" and take them with the person one at a time, before proposing the next item. Each is settled like any other: the person decides, and a fix to an agreed item is agreed again and checked again. Before showing a fix, check it yourself against `quick-check.md`'s list, so the check finds what you could not, not what you did not look for. Before recommending a fix, name the requirement or the person's words it comes from; a fix with no source goes to the person as a question, never a recommendation, because a person agreeing a fix in the flow of a review rarely checks it against the spec. Fix a finding by removing or narrowing text where you can: every sentence added is more for the next check to read. When a check of a fix finds nothing, move on; a fix that only changes wording needs no check.

A finding the full review makes that a quick check could have caught is a class of error the quick check misses: tell the person, and propose adding it to `quick-check.md`.

A change to an agreed requirement's wording, even one that keeps what it decides, sets it back to `@in-discussion` until the person agrees it again.

### Where a statement comes from

Every statement in a draft comes from one of three places:

- **From the person:** what they said. No mark is needed.
- **From the code:** mark it with its evidence, such as "(code: `src/billing/invoice.py:42`)". Read the code before you write the claim.
- **A figure,** such as a measurement, a limit's basis or a size: give a source the reader can check, such as a published study, a test anyone can rerun, or the person. Say how it was found, no more firmly than it was: a quick run of your own is not a benchmark, and a machine you happened to use is not a reference machine. An agent reading a figure stated as a measurement will treat it as the result of a rigorous process. A figure with no such source is a guess.
- **A guess:** do not write it as part of the item. Write it as a question instead, such as "Q3 (R2): Should the fee be rounded to the nearest penny?" A guess written as a requirement looks like a decision, and the build will treat it as one.

### Questions

The Questions section lists everything not yet answered, each with its number and the item it belongs to:

```markdown
## Questions

- Q3 (R2): Should the fee be rounded to the nearest penny, or kept to the exact amount?
- Q4 (Scope): Do invoices raised before this change go live get late fees?
```

Questions exist to be removed. When the person answers one, put the answer into the item it belongs to and remove the question. When none are open, the section says "None open."

## Agreement and status

Each functional requirement's status is a tag on its rule: `@in-discussion` or `@agreed`. A quality requirement's status is in its "Status:" line. You may set `@in-discussion`; only the person agrees, so write `@agreed` only when the person says so.

Each document has a `status` in its front matter: `draft` while it is worked on, `agreed` once the person agrees the whole document. Set `agreed` only when the person says so in as many words, such as "the spec is agreed". Approval of one item is not approval of the document.

## What to say in the chat

Keep chat replies short: what changed, what you need, and nothing else. The person reads the file, not the chat. Some examples:

- "Background statement drafted. Added Q1 and Q2."
- "R2 drafted. Added Q3 and Q4."
- "R2 updated: the cap is now £50. Q3 removed."
- "R2 agreed. Next is R3: what should happen when a customer disputes an invoice?"

Do not paste document text into the chat, summarise the document, or offer to draft the next items. However tempting it is to write the rest while you have the context, the person sets the pace.
