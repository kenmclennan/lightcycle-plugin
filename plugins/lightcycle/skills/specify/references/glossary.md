# Glossary

The terms the method uses. Each keeps the meaning of the standard it comes from. Use these words, and no synonyms for them, in specs, plans and the chat.

| Term | Meaning | Source |
| --- | --- | --- |
| Requirement | A condition or capability the software must have, either to meet a user's need or to satisfy a contract, standard or other formal document. | ISO/IEC/IEEE 24765, as given in SWEBOK v4, section 1.1.1 |
| Functional requirement | A requirement for observable behaviour: a policy the software enforces or a process it carries out. | SWEBOK v4, section 1.1.4 |
| Quality requirement | A requirement for a level of quality the software must show, such as response time, reliability or security, with a measure. SWEBOK calls this a quality of service constraint. | ISO/IEC/IEEE 29148; SWEBOK v4, section 1.1.7 |
| Quality characteristic | One of the nine kinds of quality in ISO/IEC 25010:2023 that a quality requirement can be about, such as performance efficiency or security. | ISO/IEC 25010, as named by the arc42 quality model |
| EARS | Easy Approach to Requirements Syntax: each requirement is one sentence in one of five patterns, using "shall". | Mavin et al. |
| Example | One concrete case of a requirement: a situation and what should happen in it. Written as a Gherkin `Example`, or as a row in a `Scenario Outline`'s `Examples:` table. | Example Mapping |
| Scenario | An example written as Given, When and Then steps. | Gherkin |
| Question | Something nobody in the conversation can answer yet. It is written down, not guessed. | Example Mapping |
| Acceptance test | An automated test, in business language, that checks the whole system through its interfaces. The acceptance tests are the record of how the system behaves. | Acceptance test-driven development (Farley) |
| Spec | The document that states the outcomes of one change: its functional and quality requirements. | This method |
| Constraint | A technology that must or must not be used, or a design decision imposed on the build. Constraints go in the plan's technology or architecture, not the spec. | SWEBOK v4, sections 1.1.6 and 1.1.10 |
| Plan | The document that states how the change in an agreed spec will be built, holding only what needs the person's judgement: its approach, technology, architecture, guardrails, testing, decisions and steps. | This method |
| Feature | A group of related requirements, written as one Gherkin `Feature`. | Gherkin |
| Rule | One requirement, written as a Gherkin `Rule` whose description holds the EARS sentence and the rationale, known by its heading, which is unique in the spec. | Gherkin; Example Mapping |
| Background statement | The opening text of a spec, under its Background heading: what the system is, why the change exists and what it delivers. With the scope and the glossary, it is the spec's context. | This method |
| Channel | One way a system is used, such as a CLI or a desktop app. Rules about the system hold through every channel; a channel's own requirements say how it carries them out. | This method |
| Resources | The section of a spec listing, with links, every file it leans on. It is the spec's manifest. | This method |
| Design rationale | Why a design decision was made: its assumptions, the alternatives considered, the trade-offs and the options rejected. | SWEBOK v4, section 3.4.6 |
