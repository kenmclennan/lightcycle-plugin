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
- **Confirming** each section or spec item in the conversation, and **agreeing** each whole document once its final review is done.

You bring:

- **Facts about the system as it is today:** what the code does, what its checks enforce and what its tests already pin, each with its evidence as a file and line. Check before you state: an agent can give a convincing answer without ever finding the key fact.
- **Plausible wrong implementations** of each requirement, and an example that each one would fail. If no example catches a wrong implementation, the requirement is not yet pinned down.
- **Gaps and vague wording:** missing cases, boundaries with no example, and words such as "quickly" or "large" that leave a decision unmade.
- **Drafting** in the agreed format and to the plain-language checklist, so the person reviews outcomes, not phrasing.

## Each part builds on the last

Do not write an outline, an agenda or headings ahead of the conversation. A document filled with headings before anything is discussed puts your guesses at its structure ahead of the person's intent, and gets in the way. Write each part only when the conversation reaches it, and let the next part grow from the agreed one.

In a spec the order is:

1. **The background statement.** Draft it from what the person has already said and the work item's description; ask for the intent only if you have nothing to draft from. Everything else flows from it.
2. **The scope:** in-scope and out-of-scope bullets that set up the next level of detail without guessing at requirements, each naming in one line a capability the change covers, never the operations it offers, the parts or values the requirements decide, or what follows from another bullet.
3. **The functional requirements,** one at a time, each drawn from an in-scope bullet. Add a group heading when the first requirement in a new group of functionality is drafted, and move a requirement into the right group when it belongs elsewhere.
4. **The quality requirements,** one characteristic at a time. Each is a second pass over the functional requirements as well as a source of new ones: what a question finds may belong in a functional group, reopen a confirmed requirement, or belong in the plan.

Add a term to the Glossary when a requirement first uses a noun or verb of the domain, or the person catches an ambiguous word, and a file to Resources when the spec first leans on it.

Once the person has confirmed the functional requirements, stop and reflect with them on how the spec reads as a whole: its grouping, its cross-references, and whether anything belongs in another part.

## Working through a section or a spec item

A section such as the background statement is worked through whole. A section that lists things of the same kind is worked through one spec item at a time: a scope statement, a glossary term, a requirement or a quality requirement. A plan's sections and plan items, such as a step or a decision, are worked through the same way. For each, follow these steps. Do not combine them or skip ahead.

1. **You write your understanding into it, as a draft,** from what the person has said. Before drafting a requirement, weigh it: would a reasonable build do anything differently for it, and is the case on a critical or common path within the use cases the scope names? If not, tell the person in one line and leave it out. Check every draft against the checklist in `plain-language.md` before you show it, and a requirement also against the well-formed check in `spec.md`, rather than leaving that to the drafting checks: a requirement confirmed with several decisions in it has to be split and confirmed again. Read it, too, against the glossary, everything confirmed and the specs the change builds on, and fix any conflict before you show it: the quick check is there to find what you could not see, not what you did not look for. When the change repeats a pattern an earlier spec set, such as a new section built the way an earlier one was, list each scope item and requirement of that spec before drafting, and carry each over, adapt it, or say in one line why it does not apply; the list is working material for you, not part of the spec. Give a requirement no tag or number: it is known by its heading. Run `scripts/format-gherkin.py` on the spec after every change to it, so tables and text keep one shape however they were edited. Fix any table it reports as broken. Then tell the person in one line what you wrote, and ask your questions about it in the chat.
2. **The person reviews it in the file.** They answer your questions and comment in the chat, naming what they comment on, or edit the file.
3. **You answer by editing the file.** Re-read the file first. Change only this section or spec item, and any deferred questions that belong to it. After every edit, check the file holds the change before you report it, because an edit can fail silently, for example when a formatter has changed the text since you last read it. Say in one line what changed.
4. **The person confirms it.** Nothing is confirmed until they say so. Commit, with what they confirmed in the commit message. Propose the next section or spec item in one line.
5. **Run a quick check of what was confirmed, when it changes what would be built:** a requirement, an example or a rule added, cut or changed in meaning. A change only of wording gets no check: a check reads the new words closely and finds a new nit in them, which becomes another item and another check, and the round never ends. Run it before moving on, so the person always knows where things stand: a check still running while the next one is discussed leaves its findings arriving out of order. Start a fresh subagent with the Agent tool, `model: sonnet`, giving it the full text of `references/quick-check.md`, its diff from the commit, the paths it lists, and the findings already recorded, so it does not report them again. Wait for its report. Several small spec items confirmed one after another may share one quick check, over their combined diff, rather than one each. Drop, without asking the person, any finding that asks to pin down what a standard implementation or an established pattern in the specs the change builds on already settles, such as how a sort orders accented names or a date format an existing report fixes: follow the standard or the pattern, and say so in a line. Add the other findings to `review.md` under "Quick checks" and take them to the person as set out in "Taking findings to the person", before proposing the next one. Each is decided like anything else: the person decides, and a fix to something confirmed is confirmed again, and checked again only if it changes what would be built. Before showing a fix, check it yourself against `quick-check.md`'s list, so the check finds what you could not, not what you did not look for. Before recommending a fix, name the requirement or the person's words it comes from; a fix with no source goes to the person as a question, never a recommendation, because a person confirming a fix in the flow of a review rarely checks it against the spec. Fix a finding by removing or narrowing text where you can: every sentence added is more for the next check to read. When a check of a fix finds nothing, move on.

A finding the full review makes that a quick check could have caught is a class of error the quick check misses: tell the person, and propose adding it to `quick-check.md`.

### Taking findings to the person

Sort every finding, from a quick check or a review, before you show the person any. A finding changes what would be built when two builds, one following the document before the fix and one after it, would do something differently. Take those with the person one at a time, each with your recommendation. Put everything else in one batch: wording fixes, findings you recommend no change for, and a review's notes on plain language and off the main paths, each in one line with your recommendation, for the person to agree in one reply or to name any they want to take further. A finding that needs no decision costs the person a full round trip when it is asked alone, and a long run of them buries the few that matter.

### Where a statement comes from

Every statement in a draft comes from the person, the code or a source the reader can check. Anything else is a guess:

- **From the person:** what they said. No mark is needed.
- **From the code:** mark it with its evidence, such as "(code: `src/billing/invoice.py:42`)". Read the code before you write the claim.
- **From a source:** a figure, such as a measurement, a limit's basis or a size, needs a source the reader can check, such as a published study, a test anyone can rerun, or the person. Say how it was found, no more firmly than it was: a quick run of your own is not a benchmark, and a machine you happened to use is not a reference machine. An agent reading a figure stated as a measurement will treat it as the result of a rigorous process. A figure with no such source is a guess.
- **A guess:** do not write it into the draft. Ask it as a question instead, such as "Should the late fee be rounded to the nearest penny?" A guess written as a requirement looks like a decision, and the build will treat it as one.

### Questions

Ask a question in the chat when the section or spec item it belongs to is under discussion, and get the person's answer there. Write it into the Questions section only when it is put off: the person defers it, it waits on another section or spec item, or on someone else, or the session ends with it unanswered. The file keeps a question across sessions; a question answered in the next reply needs no file. Each deferred question has a number and the section or spec item it belongs to:

```markdown
## Questions

- Q3 (The late fee is 5% of the unpaid amount): Should the fee be rounded to the nearest penny, or kept to the exact amount?
- Q4 (Scope): Do invoices raised before this change go live get late fees?
```

Questions exist to be removed. When the person answers one, put the answer into the section or spec item it belongs to and remove the question. When none are open, the section says "None open."

## Confirming and agreement

A section or spec item is confirmed when the person says so in the conversation. Nothing in the file records it: no tag or status line marks it, and the commit after each one is the record.

Each document has a `status` in its front matter. It stays `draft` until the final review is done. Then the person agrees the whole document once, and only then is it set to `agreed`. Set `agreed` only when the person says so in as many words, such as "the spec is agreed". Confirming one section or spec item is not agreeing the document.

## What to say in the chat

Keep chat replies short: what changed, what you need, and nothing else. The person reads the file, not the chat. Some examples:

- "Background statement drafted. Is the change for every customer, or only those on monthly plans?"
- "The late fee requirement drafted. Should the fee be rounded to the nearest penny?"
- "The late fee requirement updated: the cap is now £50."
- "The late fee requirement is waiting on the billing team's answer, so I added it as Q4."
- "The late fee requirement confirmed. Next: what should happen when a customer disputes an invoice?"

Do not paste document text into the chat, summarise the document, or offer to draft what comes next. However tempting it is to write the rest while you have the context, the person sets the pace.
