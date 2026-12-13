# Plain language

Every spec and plan is written for three readers: the person who agrees it, the agent that builds from it and the agent that reviews it. All three must understand it the same way on first reading. This checklist is how you write for them, and how you check what you wrote.

Each rule is an instruction with an example that fails it and one that passes. Apply the rules with judgement while you draft, not only at the end. A figure such as a sentence length is a prompt to look again, not a limit: splitting a sentence well takes judgement, and a word count is blind to it. The examples share one change, a late fee on unpaid invoices.

The rules are grouped by the four principles of the ISO 24495-1 plain language standard, and drawn from CAN-ASC-3.1:2025 and the US federal plain language guides, which are freely available.

## Relevant: readers get what they need

### Describe the system as it is today only where the change depends on it

- Fails: "The billing service was written in 2019 and handles invoices, refunds and credit notes. This change adds a late fee."
- Passes: "The billing service creates invoices. This change adds a late fee to unpaid invoices."
- Source: CAN-ASC-3.1, 12.5; digital.gov, "Write for the reader".

## Findable: readers can easily find what they need

### Start with the point

- Fails: "This section describes the changes made to invoice processing."
- Passes: "An invoice unpaid 30 days after its due date gets a 5% late fee."
- Source: CAN-ASC-3.1, 12.6.2; digital.gov, "Organize the information".

### State the general rule first, then the exceptions

- Fails: "Except for accounts on annual plans, and unless the invoice is disputed, a late fee applies after 30 days."
- Passes: "A late fee applies to an invoice unpaid after 30 days. It does not apply to accounts on annual plans or to disputed invoices."
- Source: digital.gov, "Organize the information".

### Name the subject in each heading

- Fails: "Details", "Other considerations".
- Passes: "Late fee on unpaid invoices".
- Source: CAN-ASC-3.1, 12.7 and 13.5.1.

### State each rule in one place only

- Fails: the 30-day limit appears in the Background, in the late-fee requirement and in the Glossary.
- Passes: the late-fee requirement states the 30-day limit. No other part repeats it, and no other requirement refers to it.

### Refer to a requirement by its heading

A bare id such as "R15" makes the reader stop and look it up, so requirements have none. A plan, and the Resources section of a spec, name a requirement by its heading.

- Fails: "markdownlint 0.42.2, the version R15 names."
- Passes: "markdownlint 0.42.2, the version the spec requires (Lint the background statement)."

### Use bold only for the labels the document's structure defines

- Fails: "The fee is **always** added."
- Passes: "The fee is added."

## Understandable: readers can easily understand what they find

### Define a term the document introduces where it first appears

- Fails: "Invoices in their grace period are excluded."
- Passes: "An invoice in its grace period, the 7 days after its due date, is excluded."
- Source: CAN-ASC-3.1, 13.1.3; digital.gov, "Avoid jargon".

### Use one term for each thing

- Fails: one requirement says "late fee" and another says "penalty".
- Passes: every requirement says "late fee".
- Source: digital.gov, "Short and simple".

### Be exact about every term, and hold to it

Be pedantic about terminology: the product's domain terms and technical terms alike. Each word should say exactly what a thing is, or how two things relate, so the reader never has to work out what a word stands for.

- Use the word the domain uses for a thing. A general word is right only where the domain uses it for exactly that thing.
- Choose the verb that describes the relation as it is, not one that only comes close.
- Use a technical term only in its established meaning.
- Use the established term where one exists, from the domain or from software, and never coin another for the same thing.
- Check a term carried over from an earlier document as if it were new. Inheriting a term does not make it right.
- Fails: "A fee is added to each record past its date, and the record's number names it."
- Passes: "A late fee is added to each invoice past its due date, and the invoice number identifies it."
- Fails: the spec coins "overdue charge" for what finance calls a "late fee".
- Passes: the spec says "late fee", the term finance already uses.

### Give a word with two meanings its context in the glossary

A word can mean one thing in the spec's format or the product's domain and another in the design, such as "rule", which is a requirement in the spec's Gherkin and something else in a domain model. Avoid the collision where another word will do. Where it cannot be avoided, give each meaning its own glossary entry, named with its context, and use the context wherever the meaning is not clear from the sentence.

- Fails: the plan says "the rules for a spec are kept apart from the command line", where the spec's requirements are written as Gherkin rules.
- Passes: the glossary has "Rule (spec format): a requirement, written as a Gherkin Rule" and "Validation rule (domain): a check the core library applies to a spec", and the plan says "validation rule".

### Spell out an abbreviation the first time, unless every reader knows it

- Fails: "Fees post to the GL."
- Passes: "Fees post to the general ledger (GL)." HTTP and JSON need no spelling out.
- Source: CAN-ASC-3.1, 13.1.9 to 13.1.11; digital.gov, "Style".

### Write the value, not a vague word

- Fails: "shortly after the due date", "large invoices".
- Passes: "30 days after the due date", "invoices over £1,000".
- Source: CAN-ASC-3.1, 13.2.1.

### Use a verb that says what happens

- Fails: "The CLI shows the spec", "the service handles the invoice".
- Passes: "The CLI writes the spec as markdown to standard output", "the service adds a late fee to the invoice".
- Source: CAN-ASC-3.1, 13.2.1. Verbs such as show, handle, process and manage leave the outcome open.

### Name a part by what it is, not only by its heading

- Fails: "Set the spec's background", which reads like changing a theme's image.
- Passes: "Set the spec's background statement", with the term in the Glossary.
- Source: digital.gov, "Avoid jargon".

### Leave out intensifiers and generic claims

- Fails: "a robust, seamless retry".
- Passes: "the job retries 3 times, 1 minute apart".
- Source: digital.gov, "Short and simple".

### Put one idea in each sentence

- Fails: "The fee is calculated nightly and emailed to the customer, who can dispute it within 14 days, which pauses the fee."
- Passes: "The fee is calculated nightly. The customer receives it by email. A dispute raised within 14 days pauses the fee."
- Source: CAN-ASC-3.1, 13.3.1; digital.gov, "Clear and short". As a prompt to look again: a sentence over about 25 words often holds two ideas.

### Use the active voice, naming who or what acts

- Fails: "The invoice is marked overdue."
- Passes: "The billing job marks the invoice overdue."
- Source: CAN-ASC-3.1, 13.3.2; digital.gov, "Writing for understanding".

### Use verbs, not nouns made from verbs

- Fails: "Perform validation of the amount."
- Passes: "Validate the amount."
- Source: CAN-ASC-3.1, 13.3.1; digital.gov, "Writing for understanding".

### State things positively

- Fails: "The fee is not waived unless the account is not in arrears."
- Passes: "The fee is waived only for accounts with no overdue invoices."
- Source: digital.gov, "Style".

### Use words, not slashes or symbols that stand for words

- Fails: "Notify by email and/or SMS."
- Passes: "Notify by email, by SMS or both."
- Source: CAN-ASC-3.1, 13.4.3; digital.gov, "Style".

### Keep each paragraph to one topic

- Fails: one paragraph covers how the fee is calculated and what the reminder email says.
- Passes: one paragraph for the calculation, another for the email.
- Source: CAN-ASC-3.1, 13.6.1; digital.gov, "Clear and short".

## Usable: readers can easily use the information

### Write each requirement so it can be read only one way

- Fails: "The system shall notify the customer and the account manager if the fee exceeds £50." It is unclear whether the condition applies to both.
- Passes: "If the late fee exceeds £50, the system shall notify the customer and the account manager."
- Source: SWEBOK v4, section 1.3.1.

### Match the format to the content

- Fails: five fee cases, differing only in amount and days overdue, written as a paragraph.
- Passes: the same cases as a table with columns for amount, days overdue and fee.
- Source: CAN-ASC-3.1, 13.6.4.

### Write steps in the order they happen

- Fails: "Send the email after calculating the fee, which happens once the invoice is marked overdue."
- Passes: "1. Mark the invoice overdue. 2. Calculate the fee. 3. Send the email."
- Source: digital.gov, "Organize the information".

## How the checklist is checked

**While drafting,** read your draft against every rule and correct what fails. For the drafting and planning checks, read the whole document against the rules once more and record any rule it still fails.

**The cold reader,** the reviewer that did not take part in the conversation, answers these questions. Wherever an answer differs from what was meant, the document has a finding:

1. What is the change, why is it being made, and what is the person asked to agree?
2. In your own words, what does each requirement, or each design item in a plan, ask for?
3. Which terms did you have to guess the meaning of?
4. Which sentences did you have to read more than once?

**The person** judges what no agent check can: whether each paragraph and example earns its place.

Do not use readability formulas or reading-level scores. CAN-ASC-3.1 calls them unreliable and says they cannot show that a document is plain language.
