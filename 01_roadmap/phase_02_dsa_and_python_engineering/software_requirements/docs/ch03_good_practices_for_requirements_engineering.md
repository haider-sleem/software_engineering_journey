# Chapter 3 — Good Practices for Requirements Engineering

> *Software Requirements, 3rd Edition — Karl Wiegers & Joy Beatty*

## 1. Requirements Development Process

Requirements development involves four main activities:

1. **Elicitation** — Gather information about stakeholder needs.
2. **Analysis** — Understand, organize, prioritize, and evaluate requirements.
3. **Specification** — Document requirements clearly using statements and diagrams.
4. **Validation** — Confirm that requirements accurately represent stakeholder needs.

* The process is **iterative and incremental**, not strictly linear.
* The activities are **interwoven**: they can overlap and repeat as the team's understanding improves.
* Requirements are progressively refined from initial ideas into precise descriptions.

### Effort Across Life Cycles

How requirements effort is distributed depends on the software development life cycle (SDLC):

| Life cycle | Requirements effort |
|---|---|
| Waterfall | Concentrated at the beginning, with some work continuing later |
| Iterative | Repeated in every iteration, with more weight at the beginning |
| Agile / Incremental | Small, repeated efforts; requirements are gathered at a high level first, then detailed for each sprint |

## 2. Requirements Engineering Good Practices

The chapter groups good practices into seven categories:

* Requirements elicitation
* Requirements analysis
* Requirements specification
* Requirements validation
* Requirements management
* Knowledge
* Project management

These practices improve communication and help teams develop and manage requirements more effectively. They are adaptable techniques, not universal rules that every project must follow identically.

Who leads a practice depends on the practice and the project. It may be:

* A business analyst.
* A product owner, in an Agile project.
* A project manager, for project-management practices.
* Other team members, depending on the nature of the practice.

## 3. Requirements Elicitation

Elicitation focuses on discovering stakeholder needs and expectations.

Useful practices include:

* Define the product vision and scope.
* Identify user classes.
* Select a product champion for each user class.
* Conduct interviews and focus groups.
* Work with user representatives to identify user requirements (using use cases, user stories, or scenarios).
* Understand the application domain.
* Identify system events and responses.
* Hold elicitation workshops.
* Observe users.
* Distribute questionnaires.
* Analyze existing documents.
* Examine problem reports of current systems.
* Reuse requirements.

A **product champion** represents a user class and works closely with the team, often with decision authority. A **focus group** gathers opinions from users but does not make decisions.

## 4. Requirements Analysis

Analysis helps determine what the requirements mean and whether they are appropriate.

Useful practices include:

* Model the application environment.
* Model the requirements (represent them visually to reveal errors, conflicts, and gaps).
* Create prototypes.
* Analyze feasibility.
* Prioritize requirements.
* Create a data dictionary.
* Resolve ambiguity, conflicts, and gaps, negotiating when stakeholders disagree.
* Analyze interfaces.
* Allocate requirements to subsystems.
* Specify nonfunctional requirements (quality attributes).
* Decompose high-level requirements into appropriate levels of detail.
* Represent requirements in multiple ways (for example, text and diagrams, or requirements and tests) to reach a shared understanding and reveal problems that a single representation might hide.

The aim is enough precision to estimate realistically and to move on to design and testing.

## 5. Requirements Specification

Specification communicates requirements in a clear, structured form.

Useful practices include:

* Adopt requirements document templates.
* Identify the origin of each requirement.
* Give each requirement a unique identifier.
* Record business rules.
* Document requirements consistently, clearly, and in a form that is accessible and reviewable by their intended audiences.

## 6. Requirements Validation

Validation checks whether the documented requirements are correct and adequate for stakeholder needs.

Useful practices include:

* Review requirements with stakeholders.
* Test requirements for quality.
* Define acceptance criteria.
* Simulate requirements when appropriate.

## 7. Requirements Management

Requirements management maintains control over requirements as a project changes.

Key ideas include:

* Track requirements and their status.
* Track requirements issues (problems, questions, and gaps) until they are resolved. This is different from tracking requirement status.
* Manage changes systematically.
* Maintain traceability between requirements and related project work.
* Keep requirements information organized and current.
* Define a change control process.
* Perform change impact analysis (analyze the effect of proposed changes before accepting them).
* Establish baselines and control versions of requirements sets.
* Keep a change log (date, what changed, who changed it, and why).
* Maintain a traceability matrix linking functional requirements to design elements, code, tests, and higher-level requirements.
* Use a requirements management tool.

## 8. Knowledge and Project Management

### Knowledge

* Educate developers about the application domain.
* Share requirements knowledge among project participants.
* Capture lessons learned from previous projects or iterations, and share that knowledge and experience.
* Train business analysts.
* Educate stakeholders, such as user representatives and managers, about requirements practices.
* Create a glossary of terms to reduce misunderstandings.

### Project Management

* Define a requirements engineering process.
* Plan the requirements approach.
* Base project plans on requirements.
* Track the effort spent on requirements activities.
* Renegotiate commitments when requirements or circumstances change.
* Review lessons learned and use them to improve how future projects are managed.
* Select an appropriate life cycle.
* Estimate the effort for requirements activities.
* Identify requirements decision makers.
* Manage requirements risks.

## 9. Introducing Good Practices

* Start with practices that offer high value and are relatively easy to implement.
* Adapt practices to the project's needs, size, and environment.
* Improve the process incrementally rather than attempting to introduce every practice at once.
* Use a value versus difficulty matrix to choose practices: start with high-value, low-difficulty ones.
* Choose practices that fit the organization's culture and the project's resources.
* Value and difficulty ratings are relative: they differ between organizations and between projects.

## Key Takeaways

* Requirements engineering is both a technical and a communication activity. *(Summary wording, not a quotation from the authors.)*
* Elicitation, analysis, specification, and validation are interwoven and iterative.
* Clear, validated, and well-managed requirements reduce misunderstandings.
* Good practices should be selected and adapted to the project rather than treated as a rigid methodology.
