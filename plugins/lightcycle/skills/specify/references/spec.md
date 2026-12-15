# The spec

This file says what goes in a spec, how each part is written, the template, and the checks you run before the spec review. Read it before writing anything in phase 1.

## What a spec is

A spec describes one change to one codebase: what it adds to, changes in or removes from the system's behaviour. It states outcomes only, meaning behaviour and qualities that can be seen from outside the system. Once the change is built, its requirements live on as acceptance tests, which are the complete record of how the system behaves. The spec is the record of one change, not of the whole system.

A spec does not have to be perfect before it is built. Get it into a good state, with no gap that would cause a defect or strange behaviour on a critical or common path, then plan and build it, and refine it by amendment as building teaches you more. That is not a licence for short cuts: weigh the time and effort a decision takes against what it returns.

One spec is one change, released as one pull request. A change that cannot go out in one pull request, such as a migration that renames a table and needs backwards compatibility, is a sequence of specs, each naming the ones it follows in its Scope.

## What belongs in the spec and what belongs in the plan

Ask: can it be checked through the system's interfaces without knowing how the system is built? If it can, it is an outcome and belongs in the spec. If it cannot, it belongs in the plan.

- **In the spec:** what a user or calling system sees and can rely on, including the contract of a public interface (a CLI's commands and options, an API's endpoints), the data a user sees kept, and measurable qualities such as response time.
- **In the plan:** technology choices, internal APIs, database schemas, migrations, the parts of the code a change touches, and design decisions, including architectural ones the person imposes.

A second test, from SWEBOK: a functional requirement would still be needed on a computer with infinite speed, unlimited memory and no failures. Anything else constrains the technology, and goes in the plan.

## Which cases to decide

A spec can always say more: every input can fail in another way, and every misuse has a variant. Weigh each case by its risk and its value before drafting it. Specify the behaviour the change is for, and the critical and common paths through it, most of all where business rules are complex or interact, and leave the rest. Decide a case in the spec only when it passes one of these tests:

1. **A caller relies on the result,** such as a field, an exit code or a message an agent or script reads.
2. **The build would otherwise decide it silently,** and two reasonable builds, or two channels, would decide it differently.
3. **It would lose data the person did not ask to lose,** such as a half-written file or a change overwritten by another. A case about data an earlier version wrote passes this test only when that version has been released, so such data can exist.

A case that passes none is over-specifying, and is left out. So is a requirement no reasonable build would do anything differently for, such as a time limit every reasonable build meets with room to spare: it costs a review and a test and changes nothing. This applies most to quality requirements. Misuse the caller asked for, such as raising an invoice for a customer who was deleted a moment before, cannot all be foreseen. Failures common to any system, such as a full disk or a denied permission, are covered by one general requirement, such as "say what was wrong and change nothing", not by one requirement for each cause.

For each input the change takes, go through the cases below while drafting, and decide each one that passes a test. These are the cases a cold reviewer raises every time, so deciding them early saves a review round. They are prompts, not requirements: a case that passes no test is left out.

- **Text:** empty; only whitespace; whitespace at either end; a line feed, a carriage return on its own, and a carriage return and line feed together; characters the output format treats as markup; text that a reader of the output would read back differently.
- **Files and paths:** no file; a file in a folder that does not exist; a file that cannot be read or written; a file that is not the format; a file in the format with a part missing, of the wrong type or with an unknown value; parts the system does not know.
- **Command lines:** `--help` and the tool run with nothing after it; options before and after positional arguments; an option given twice; an unknown option; a command refused for more than one reason at once.
- **Numbers and amounts:** zero; negative; the largest and smallest allowed; one past each limit; fractions where only whole units make sense; rounding, and in which currency.
- **Dates and times:** the same instant in two time zones; a change to or from daylight saving; the end of a month and 29 February; a date in the past or far in the future.
- **More than one at once:** two callers changing the same thing together; a request repeated after a timeout; a change that fails halfway.

## Naming other tools and people

Name another tool, product or system only where the change depends on it: the system must work with it, as a file format, a linter whose rules decide what is accepted, or a service it calls. Then the name is part of the requirement, and removing it would change what is built.

Where a requirement takes a lesson from another tool, even one the person built, write the lesson, not the tool. A name used as an example or an origin does harm in four ways:

- **The spec stops standing alone.** A reader who does not know the tool cannot tell what the reference asks of them, and the builder and the reviewer read the spec without the conversation that made the reference meaningful.
- **It invites copying.** The builder may reproduce how the other tool works, which is design, when the spec should state only the outcome.
- **It goes stale.** The other tool changes, and the reference quietly becomes a false claim that someone must keep checking.
- **It is provenance, not requirement.** Where an idea came from belongs in the commit message or a process log.

Name real people only as the spec's authors, as the source of a requirement or a cited work, or where a requirement is about them. Use made-up names in examples, such as `Alex Example <alex@example.com>`, and a made-up product or agent rather than a real one: a real name can be taken for real data, carries authority it has not earned in the spec, and puts a person's details in a document that may travel further than they expect.

## Structure

A spec has a title, front matter naming its authors, and these sections. A section with nothing in it is left out, so a small change gets a short spec.

The spec states the change and nothing about how a spec is written. Do not explain its format, where a requirement's source comes from, how its groups are arranged or how its examples become tests: that is the method's, and a reader takes it as commentary, not part of the spec.

The first three sections are the spec's context: they summarise the spec and give the reader an entry point, so that what follows is understandable. Each part says only what the part before it leaves open: the background statement why the change exists and what it delivers, the scope which capabilities it covers, and the requirements how each one behaves. No part repeats another, or states what follows from another or from an earlier spec, such as that a new kind of item gets an id the way every item does. "Context" is only the name of that part of the document, not a heading.

1. **Background:** the background statement. It sets the setting: what the system is, why the change exists and what it delivers, in a few paragraphs. It names what the change delivers in outline, not the operations, parts or values the requirements decide.
2. **Scope:** what the change covers and what it leaves out, as bullet points under "In scope" and "Out of scope", and the specs it builds on, when it is part of a sequence. Each in-scope bullet becomes one or more requirements. It names in one line a capability the change covers, such as "Late fees on unpaid invoices", never the operations the capability offers, the parts a thing holds, its values and messages, or what follows from another bullet or an earlier spec, such as the number each invoice is given: those are decided once, in the requirements drawn from it. A bullet that says less than its requirements agrees with them, and is not extended when a requirement is refined. The scope also names the use cases the change is built for, such as one clerk raising invoices through the web app. A case outside them, such as two clerks editing one invoice at once, gets no requirement, however easy it is to imagine.
3. **Glossary:** the domain's language: the nouns for the things people in the domain work with, and the verbs for what they do to them, each with the one meaning it has in this domain, as a table with a column for the term and one for its meaning. It serves two purposes. It names the domain's concepts, and it settles what a word means here when it means something else elsewhere: in the spec's own format, in software, or in everyday use. Its value outlives the spec: once the change is delivered, its terms are merged into the product's glossary, and the plan's types and operations and the tests' steps are named with them.
   - **Include** every noun and verb of the domain the spec uses, even one whose meaning is ordinary, and a word a reader could take another way, saying which meaning it has here, such as "Statement (billing): the monthly summary of a customer's invoices and payments", not a statement in code or in speech.
   - **Define** each term as the domain uses it, saying how it relates to the other terms, such as what holds what or what an action changes. A definition that only rewords a dictionary tells the reader nothing.
   - **Leave out** a rule or a value, such as what counts as empty text or which number an invoice gets: a requirement states it. A copy in the glossary drifts from the requirement the first time either is amended.
   - Fails: "Blank: text that is empty or only whitespace", a rule the examples show, and "Invoice: a bill sent to a customer", which says nothing a reader did not know.
   - Passes: "Invoice: what a customer is billed for one month, holding one or more charges", "Late fee: a charge added to an invoice that is unpaid after its due date" and "Waive: remove a late fee from an invoice, keeping a record that it was charged".
4. **Resources:** every file the spec leans on, such as wireframes, prompts or a guide's text, each linked and described in a line. It is the spec's manifest: anything in the spec folder's `assets/` is listed here.
5. **Functional requirements:** behaviour the system must show, in Gherkin, grouped by functionality.
6. **Quality requirements:** levels of quality the system must show that no example can show, each with a measure and the way it is checked, each classified by an ISO/IEC 25010 characteristic.
7. **Questions:** every question put off to be answered later. Questions are a work in progress, there to be removed: the spec cannot be agreed, and phase 2 cannot start, until this section is empty.

## Writing the functional requirements

The functional requirements are written in Gherkin, so that the spec's examples are the acceptance tests with no translation, and each requirement's reason travels into the codebase with its feature file.

- **Each group of related functionality is a `Feature`.** Group requirements by what they are about, such as raising an invoice, adding late fees, taking payments and sending statements, never in the order they were discussed. Name the feature with a verb-led statement of what a person or the system does, such as "Apply late fees to unpaid invoices", never a noun such as "Late fees", which names a topic without saying what happens. The feature's description says in a line what the group covers. Each feature is its own `gherkin` block under a level 3 heading with the same name.
- **Order the features so a reader can follow the change:** in the order a user meets the behaviour, or by how central it is to the system, so raising an invoice comes before cancelling one.
- **Each requirement is a `Rule`.** The rule's name is its one-line heading, which states the rule in short, such as "A late fee is capped at £50", never a topic, such as "The late fee cap". No two requirements in a spec share a heading: people, the plan and Resources refer to a requirement by its heading. Its description holds the EARS sentence, any short statement of the business rules it rests on, and the rationale. A rule has no tag and no number.
- **Each example is an `Example`,** or a `Scenario Outline` with an `Examples:` table when the cases differ only in their values. Its name states the case and what happens in it, such as "A fee over the cap is held at £50" rather than "The fee on £1,500", so a failing test says which behaviour broke.

### Rules about the system, and rules about each channel

A system may be used through more than one channel, such as a web app and an API. Separate what is true however the system is used from how one channel carries it out:

- **Requirements about the system** name the system as their subject and state the rule, such as "The invoice service SHALL refuse the payment, saying the amount cannot be negative, and leave the invoice as it was." Their examples use steps any channel's protocol driver can carry out, so the same acceptance tests run through each channel.
- **A group for each channel** says how that channel carries the system's requirements out: status codes and error bodies, saving straight away or on submit, pages and forms, input from an upload. A channel requirement may list the system requirements it applies to, such as every refusal.

A channel that holds state, such as a web form with unsaved changes, behaves differently from one that holds none, such as an API that reads and writes the invoice on every request. Keep that difference in the channel's group, not in the rules about the system.

### The EARS sentence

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
- Write the pattern keywords in capitals inside Gherkin (WHEN, WHILE, IF, THEN, WHERE, SHALL), because a Gherkin description is plain text. A tool that renders the spec may show the system in bold and the keywords in italics instead.
- Name a part of the system a user or caller can see as the subject, not an internal class.
- Describe the trigger as what the person or caller does, such as "a clerk raises an invoice", not as a request to the system.
- Write a value a test can check: "30 days", "HTTP 401", "within 2 seconds". Never "soon", "large", "fast" or "as appropriate".
- Say only what the system can observe. A requirement may depend on who is calling only where the system can tell, such as by a sign-in or a role; otherwise it names what the caller asks for, such as an output format, or what the system records as given.
- A requirement holds one decision: one EARS sentence, or two that cannot change apart, of about 40 words at most. A long requirement is hard to read and hard to check, so split it into requirements of their own. The exception is a list that is the public interface, such as a CLI's commands. When you split a confirmed requirement, compare the spec before and after: every SHALL, condition and qualifier must land in a rule, not only in a rationale or an example.

### Rationale and source

The rationale gives whoever maintains the software the reasons for a requirement. It matters most where the choice is not obvious from the requirement alone, because a constraint lay behind it, such as compatibility with an older system, a licence or a business compromise: without the reason, a maintainer may undo the choice and break what it protected.

Frame it with the "why" questions behind each decision the requirement makes: why the system needs this at all, why this behaviour rather than another, why at this level of detail. Then answer them in one or two short paragraphs:

- **The need:** what goes wrong without the requirement, and for whom, as a consequence for a named party, such as a clerk, a customer or a reader of the export.
- **The choice,** only where the person chose between behaviours: the one rejected and what decided it.

Every claim in it comes from one of three places: what the person said, a source a reader can check, or what follows from the spec itself. Anything else is a guess, however reasonable it sounds, such as that a design is easier for agents or that people usually work a certain way: ask the person why instead. Leave out:

- a benefit to the implementation, such as that a design lets a library do the work: that is design, and belongs in the plan;
- a bare virtue, such as simpler, clearer or consistent;
- anything about how the spec itself is written, such as that a list of commands is a public contract;
- speculation about future changes, such as "revisit if" lines: they invite the builder to design for a change nobody asked for.

- Fails: "Rationale: the cap is consistent with how other fees work, and could be revisited if customers complain."
- Passes: "Rationale: customers on large invoices saw an uncapped fee as punitive and left. A flat fee was rejected because it is out of proportion to small debts."

Begin it with "Rationale:" on its own paragraph in the rule's description, so a tool can tell it from the EARS sentence.

The source says whom to go back to about a requirement. A spec names its authors in its front matter, and a requirement's source is its authors unless it says otherwise. Add a line "Source:" to a rule's description only when the source is someone or something else: a person by name, or a link to a record a reader can open, such as a document, an issue or a pull request comment. Never write "the person", and never a date or a description of a discussion nobody can open.

### Examples

Every requirement has examples, and every example belongs to exactly one requirement. Examples sit inside their rule and are never moved elsewhere, because a requirement and its examples are checked together.

- Each step names an operation the system actually offers through the channel's protocol driver, and the step that checks the result reads the system back through one of them, such as "reading invoice INV-1042 shows a late fee of £5". Never use a word from a channel the requirement does not cover, such as "clicking" in an API.
- An example that only restates the sentence adds nothing. Examples earn their place on the boundaries.
- Each rule's examples show the case the rule exists for: the one a plausible wrong build gets wrong. A rule that an invoice number is never reused needs the case of a cancelled invoice's number, not only a clash with an invoice still open, which any uniqueness check catches.
- Choose examples that would catch a wrong implementation. Include the boundaries (29 and 30 days, not 10 and 60), the cases where behaviour changes, and at least one case that fails on the system as it is today. For each requirement, think of the plausible wrong ways to build it, such as an off-by-one on the day count or a cap applied before the percentage, and make sure an example would fail each one.
- When a third-party tool decides an example's outcome, such as a linter, a parser or a file format, run the example through that tool before the person confirms it, and record the result. An outcome nobody ran is a guess.
- When a requirement checks one part of a larger output, such as one section of an export, an example shows only that part, and one example shows where the part sits. An example that shows the whole output grows with every later change.
- Keep steps short. Gherkin keeps each step on one line, so put the setup every example shares in a Gherkin `Background` block and long values in an example table.
- A requirement nothing can observe, such as "timestamps cannot be set directly", may have no example. Say so in its rationale, and check it in the plan instead.

### The public interface

When the change adds or changes an interface that callers use, such as a CLI's commands or an API's endpoints, the interface is part of the spec: callers rely on its names, and renaming one breaks them. Draft the whole interface first, as one requirement in the channel's group listing every command or endpoint with its arguments and options and the requirements it carries out, so the person can judge its naming, its consistency and what is missing as a whole. Then work through each command in detail. Drafting one command at a time hides the shape of the whole.

The interface includes what callers read back as well as what they send. A machine-readable output, such as a command's JSON report, is part of the contract: list its fields with the interface, because agents and scripts parse them.

For each command, decide with the person what happens to input it should not accept: an option it does not know, options that conflict, such as two sources for one value, and, for an input with a fixed set of values, a value outside the set and a value in another case. These are easy to leave to the build, which decides them silently.

Do not write out help text or messages word for word: the requirements decide what they must say, and exact wording would only make the tests break on every rephrasing. Text the person must agree as text, such as a guide an agent reads, goes in Resources as its own file.

### Requirements stand alone

A requirement has no number. A heading says what the requirement is about, where a number makes the reader stop and look it up. A requirement never refers to another requirement, in its rule, its rationale or its examples. It becomes an acceptance test, which cannot follow a reference, and a reader would have to take in the other requirement before this one. State what the requirement needs itself. A term of the domain that several requirements use goes in the glossary; a business rule that several requirements share, such as what counts as empty text, is stated in each, and each one's examples pin it, so the copies cannot drift apart unnoticed. Only Resources and the plan point at a requirement, by its heading, such as "(A late fee is capped at £50)".

A requirement or a glossary entry never names another spec or refers to another spec's requirements. Both outlive the spec, as acceptance tests and in the product's glossary, where such a reference is left dangling. State the business rule itself, or rely on a requirement already written for every case, such as one for every request. Only the background statement and the scope, which describe this one change, may name another spec. They name only specs that exist. Say what the change leaves out, not which later spec or version will add it: a promise about future work goes stale as plans change, and invites the build to prepare for it.

### A complete group

````markdown
### Apply late fees to unpaid invoices

```gherkin
Feature: Apply late fees to unpaid invoices
  The invoice service adds a late fee to an invoice left unpaid.

  Rule: The late fee is 5% of the unpaid amount, capped at £50
    WHEN the invoice service adds a late fee to an invoice, the invoice
    service SHALL set the fee to 5% of the unpaid amount, up to a maximum of
    £50.

    Rationale: a percentage keeps the fee in proportion to the debt; the cap
    keeps large invoices from attracting fees customers see as punitive.

    Scenario Outline: The fee for an unpaid amount
      Given an invoice with an unpaid amount of <unpaid amount>
      When the invoice service adds a late fee to it
      Then the late fee is <late fee>

      Examples:
        | unpaid amount | late fee |
        | £200.00       | £10.00   |
        | £1,000.00     | £50.00   |
        | £1,500.00     | £50.00   |
```
````

## Quality requirements

A quality requirement states how well the system must do something, with a measure, where no example through the system can show it: a response time, a recovery time after a failure, a level of availability. It is checked by a measurement or an architecture check, not an acceptance test.

### Asking the characteristics

Once the person has confirmed the functional requirements, ask them about each of the nine ISO/IEC 25010:2023 characteristics in turn, one at a time. Each characteristic is a prompt to look at the change from a new side, not a slot to fill. A question may find:

- **Nothing.** Move on, and write nothing: an absence is not a requirement to be met.
- **Behaviour an example can show,** such as text kept exactly as given, an error that says what was wrong, or a file never left half written. Write it as a functional requirement in the group it belongs to, in Gherkin, even though a quality question found it.
- **A defect in a confirmed functional requirement.** The characteristics are a second pass over the functional requirements as well as a source of new ones. Reopen the requirement and work it through again.
- **A measurable quality** no example can show. Write it as a quality requirement.
- **Something about how the system is built, tested or delivered,** such as the test suite or the release process. It is not an outcome of this change: it belongs in the plan, or in its own work item.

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

The characteristic names follow the arc42 quality model's account of ISO/IEC 25010:2023 (<https://quality.arc42.org/standards/iso-25010>).

### Writing a quality requirement

A quality requirement is prose, not Gherkin, because a measurement or an architecture check is not a scenario through the system. Write each under a level 3 heading with its title, then:

- a line naming its characteristic: `Characteristic: performance efficiency.`;
- the EARS sentence, with a value a measurement can check and the conditions it is measured under;
- the rationale, beginning "Rationale:";
- a line beginning "How it is checked:" naming the kind of check, such as a benchmark or an architecture check, and what it counts. Where and how often it runs belongs in the plan.

Before writing one, ask whether an example through the channel's protocol driver could show it. If one could, it is a functional requirement.

```markdown
### An invoice page loads within 1 second

Characteristic: performance efficiency.

WHEN a clerk opens an invoice with 500 lines, the web app SHALL show it within 1 second in at least 95 of every 100 loads, on the reference setup: the production database size, one server and no other heavy load.

Rationale: a clerk works through many invoices in a session, and waiting on each breaks their flow. About 1 second is the published limit for keeping a person's flow unbroken (Miller, 1968).

How it is checked: a load test that opens a 500-line invoice 100 times on the reference setup, and counts the loads that finish within 1 second.
```

## Template

Create `spec.md` from this template, with only the front matter, the title and the Background heading. Add each later section when the conversation reaches it, never ahead of it.

```markdown
---
item: <ID>
status: draft
authors:
  - <the person's name>
---

# <ID> <title>

## Background
```

The sections, in order, once they exist:

````markdown
## Background

<The background statement.>

## Scope

In scope:

- <what the change covers>

Out of scope:

- <what it leaves out>

## Glossary

| Term   | Meaning                                                   |
| ------ | --------------------------------------------------------- |
| <term> | <its one meaning, and how it relates to the other terms>. |

## Resources

- [<name>](assets/<file>): <what it is and which requirement uses it>.

## Functional requirements

### <verb-led feature name>

```gherkin
Feature: <verb-led feature name>
  <what the group covers>

  Rule: <one-line heading>
    <EARS sentence>

    Rationale: <the reasons>

    Example: <the case and what happens>
      Given ...
      When ...
      Then ...
```

## Quality requirements

### <one-line heading>

Characteristic: <characteristic>.

<EARS sentence with a measure>

Rationale: <the reasons>

How it is checked: <the kind of check and what it counts>

## Questions

- Q1 (<section or spec item>): <the question>
````

## The drafting checks

Run these when the person has confirmed every requirement and every quality characteristic has been asked, before the spec review. Write the results to `review.md` in the spec folder under a heading "Drafting checks", one line per check with its result and evidence. Where a check fails, fix it if the fix needs no decision; otherwise add a question for the person.

1. **The Gherkin parses and is formatted.** Run `scripts/format-gherkin.py` on the spec, which aligns every example table and wraps the free text in each `gherkin` block at 80 characters; prettier does not touch fenced blocks. It also reports a table whose header has an empty cell, or whose rows differ in their number of cells, and leaves that file unchanged: a Gherkin parser accepts such a table, and an example row merged into the row above never runs. Fix each table it names. Then run every `gherkin` block through a Gherkin parser, such as `@cucumber/gherkin`, and record the result.
2. **Each requirement is well formed.** It follows one EARS pattern, uses "shall", can be read only one way, can be tested, meets a need the person stated, uses the person's vocabulary, and depends only on what the system can observe.
3. **Each requirement is complete and earns its place.** It has a rationale and examples, or says in its rationale why it has none. Each rationale states the need, and the rejected alternative where a real choice was made, and every claim in it comes from the person, a checkable source or the spec: none rests on a benefit you supplied, a benefit to the implementation, a bare virtue or speculation about future changes. Each requirement would change what a reasonable build does; one that would not is removed.
4. **Requirements are grouped by functionality,** and rules about the system are separate from each channel's group. Each feature's name is a verb-led statement of what happens, the features are in an order a reader can follow, each requirement's heading states its rule and is unique in the spec, and each example's name states its case and what happens in it.
5. **The examples catch wrong implementations.** For each requirement, name the case it exists for and the example that shows it. List two or three plausible wrong implementations and the example each one fails. If one fails no example, add an example or a question. When a change removes or narrows something the system does today, one wrong implementation is always to add the new way and keep the old: the requirement names what is removed, and an example shows it refused.
6. **Each step is an operation the channel offers.** No step uses a word from another channel.
7. **The change is visible today.** At least one example fails on the system as it is today. Name it, and the code that shows it would fail.
8. **Claims and figures are true and sourced.** Every statement about how the system works today has evidence you have checked, as a file and line. Every figure has a source a reader can check, and is stated no more firmly than that source supports.
9. **Nothing belongs in the plan.** No requirement names a technology, an internal design or a part of the code, or is about how the system is built, tested or delivered.
10. **Quality requirements cannot be shown by an example.** Each has a measure and a "How it is checked" line; one an example could show is a functional requirement.
11. **Tool-decided examples were run.** Every example whose outcome a third-party tool decides has been run through that tool, with the result recorded. Where readers of the output may use different versions or implementations of a standard, such as YAML 1.1 and 1.2 parsers, run it through each one likely to be used, or name the version the spec requires.
12. **The public interface is listed in one place,** where the change has one.
13. **The spec says nothing about its own format.** No passage explains how the spec is written.
14. **Other tools and people are named only where the change depends on them.** Each tool, product or system named is one the system must work with; each real person is an author, a source or the subject of a requirement; examples use made-up names.
15. **The spec agrees with itself.** For each input, list every way it enters the system, such as each command or option that takes it, and check that every rule on that input covers all of them. For each case decided for one operation, such as a missing folder, check the operations beside it decide it too, the same way. Quote each message in one set of words wherever it appears. Check each example's output against every other requirement it touches, such as an export against the requirement on how it is read back.
16. **Requirements stand alone.** No requirement refers to another requirement or names another spec, and no glossary entry names another spec. Each pointer from Resources gives a heading that matches a requirement. No requirement restates one an earlier agreed spec states for every case, such as that no invoice number is ever reused: a later spec that adds credit notes states only that a credit note is numbered like an invoice.
17. **Every resource is listed and linked,** and every link in Resources opens.
18. **Plain language.** The spec passes the checklist in `plain-language.md`, and uses one term for each thing across the spec and its resources.
19. **The glossary is the domain's language.** List the nouns and verbs the requirements use for the domain's things and what is done to them: each is in the glossary, defined by how it relates to the others, and no entry is a rule or a value that an example shows.
20. **Each section stays at its level.** The background statement and every scope bullet name what the change delivers and which capabilities it covers. Each one that names an operation, a part, a value or a message a requirement decides, or states what follows from another bullet or an earlier spec, fails: cut it to the capability. One that says less than the requirements agrees with them.
21. **No open questions.** The Questions section is empty.
