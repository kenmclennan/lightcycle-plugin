# Glossary

The terms the method uses. Each keeps the meaning of the standard it comes from. Use these words, and no synonyms for them, in specs, plans and the chat.

| Term | Meaning | Source |
| --- | --- | --- |
| Requirement | A condition or capability the software must have, either to meet a user's need or to satisfy a contract, standard or other formal document. | ISO/IEC/IEEE 24765, as given in SWEBOK v4, section 1.1.1 |
| Functional requirement | A requirement for observable behaviour: a policy the software enforces or a process it carries out. | SWEBOK v4, section 1.1.4 |
| Quality requirement | A requirement for a level of quality the software must show, such as response time, reliability or security, with a measure. SWEBOK calls this a quality of service constraint. | ISO/IEC/IEEE 29148; SWEBOK v4, section 1.1.7 |
| Quality characteristic | One of the nine kinds of quality in ISO/IEC 25010:2023 that a quality requirement can be about, such as performance efficiency or security. | ISO/IEC 25010, as named by the arc42 quality model |
| EARS | Easy Approach to Requirements Syntax: each requirement is one sentence in one of five patterns, using "shall". | Mavin et al. |
| Example | One concrete case of a requirement: a situation and what should happen in it. Written as a Gherkin `Example` (Gherkin's synonym for `Scenario`) in Given, When and Then steps, or as a row in a `Scenario Outline`'s `Examples:` table. | Example Mapping |
| Question | Something the draft needs that only the person can decide, never guessed. It is asked in the chat, and written into the Questions section only when it is put off. | This method, after Example Mapping |
| Acceptance test | An automated test, in business language, that checks the whole system through its interfaces. The acceptance tests are the record of how the system behaves. | Acceptance test-driven development (Farley) |
| Spec | The document that states the outcomes of one change: its functional and quality requirements. | This method |
| Constraint | A technology that must or must not be used, or a design decision imposed on the build. Constraints go in the plan's technology or architecture, not the spec. | SWEBOK v4, sections 1.1.6 and 1.1.10 |
| Plan | The document that states how the change in an agreed spec will be built, holding only what needs the person's judgement: its approach, technology, architecture, guardrails, testing, decisions and steps. | This method |
| Feature | A group of related requirements, written as one Gherkin `Feature`. | Gherkin |
| Rule | One requirement, written as a Gherkin `Rule` whose description holds the EARS sentence and the rationale, known by its heading, which is unique in the spec. | Gherkin; Example Mapping |
| Background statement | The opening text of a spec, under its Background heading: what the system is, why the change exists and what it delivers. With the scope and the glossary, it is the spec's context. | This method |
| Channel | One way a system is used, such as a web app or an API. Requirements about the system hold through every channel; a channel's own requirements say how it carries them out. | This method |
| Work item | A unit of work that raises one PR, as lightcycle defines it. A spec and its plan are written for one work item, and named after its id. | Lightcycle |
| Section | One area of a spec or a plan under its own heading, such as the background statement, the scope or the glossary. | This method |
| Spec item | One of a list of the same kind of thing within a section of a spec, such as a scope statement, a glossary term, a feature or a quality requirement. | This method |
| Plan item | One of a list of the same kind of thing within a section of a plan, such as a step or a decision. | This method |
| Design quality | One of the eight characteristics SWEBOK V4 lists for a design to address, such as concurrency or data persistence. The plan covers them; they are not ISO/IEC 25010 quality characteristics, which the spec's quality requirements are written against. | SWEBOK V4, Software Design, section 3 |
| Protocol driver | The test code that carries out an example's steps through one channel, such as HTTP calls for an API or browser automation for a web app. | Farley, four-layer acceptance tests |
| Business rule | A policy of the domain that the software enforces, such as what counts as an overdue invoice. | This method |
| Confirm | The person's decision that a section or spec item is right, made in the conversation. The commit after it records it. | This method |
| Agree | The person's decision on a whole spec or plan, once its final review is done. Its `status: agreed` records it. | This method |
| Finding | A problem a check or a review reports that only the person can decide. It is kept in `review.md` until it is resolved. | This method |
| Quick check | A cold check, by a fresh subagent, of what the person has just confirmed. | This method |
| Review | A cold read of a whole spec or plan, by a fresh subagent, before the person agrees it. | This method |
| Guardrail | A check that runs in CI and holds the architecture in place, such as a dependency rule. | This method |
| Resources | The section of a spec listing, with links, every file it leans on. It is the spec's manifest. | This method |
| Design rationale | Why a design decision was made: its assumptions, the alternatives considered, the trade-offs and the options rejected. | SWEBOK v4, section 3.4.6 |
