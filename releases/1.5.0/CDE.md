# Capability-Driven Engineering (CDE)

*A standard for designing reliable systems built on AI agents.*

**Version:** 1.5.0 (Enforcement Precedence and Plain Language)  
**Status:** Approved standard  
**Scope:** AI agents, skills, tools, context, workflows, and the systems that control them.

## 1. The idea

Start with what the system needs to achieve. Work out what abilities that takes, decide who is responsible for each, and agree how they fit together. Only then choose the agents, models, skills, and tools that do the work.

Use AI where the work needs judgment, and ordinary software where the right behavior can be written down exactly. Lay out the workspace so an agent can find its way by reading it. Files tell it where to go, what to read, and where to put its results. Set up the environment so agents reuse proven expertise and cannot easily do the wrong thing. Check important results against evidence. Learn from what happens in practice and fix the system, not just the one result. Give agents more autonomy only when they have shown they are reliable and an owner has approved it.

In short, share expertise, give every responsibility an owner, connect the parts through written agreements, and grant autonomy only on evidence.

CDE applies to a single reusable skill as well as to a large platform of autonomous agents. It does not require several agents, a particular model, or a workflow engine. A folder-based workspace that people and agents can both read (Section 6) is the default for structured agent work. Use something else only when the requirements justify it. CDE is a proposed, vendor-independent method. It is not a certified standard and no independent study has tested it.

### Reading the standard

**MUST / MUST NOT** means required or prohibited where it applies. **SHOULD** means the default. If you do something else, write down why and assess the consequences. **MAY** means optional. In a requirement bullet, a plain instruction that states a mandatory obligation without the word MUST (for example, "Never put secrets in a skill") has the force of MUST or MUST NOT. Examples and diagrams are illustrations, not requirements.

Requirement IDs leave out the `CDE-` prefix (`CTR-03` means `CDE-CTR-03`). A bullet labelled `CTX-01–03` covers CTX-01, CTX-02, and CTX-03. IDs keep their meaning across versions so you can still trace earlier decisions to them. This text defines the proposed v1.5 obligations. To check work done against an earlier version, use that version.

### Words used in this standard

| Word | Meaning here |
|---|---|
| Consequential | Describes what the system does: an action or result that could cause harm, cost money, expose data, break the law, or be hard to undo. Examples are merging code to production and sending a message to a customer. Reading files and drafting a report usually are not. |
| Significant change | Describes a change to the system itself, such as its model, skills, tools, contracts, workspace, or knowledge, that could alter how it behaves, what it produces, or how safe it is. Several requirements call for testing or checking again after a significant change. Switching to a new model is significant. Fixing a typo in a skill is not. |
| Candidate | A result that has been produced but not yet accepted, such as a code change awaiting review. |
| Stage | One step of a workflow with a single job, such as plan, implement, or verify. |
| Handoff | The result one stage or agent passes to the next. |
| Gate | A checkpoint that lets work continue, stops it, or sends it to a person to decide, based on evidence and policy. |
| Run | Carrying out one piece of work from start to finish. A run can take several attempts. |
| Unattended | Running with no person watching each step. |
| Official source | The single place where a rule, fact, or setting is maintained. Every other copy points to it. |
| Escalate | Hand a decision to a person or higher authority instead of guessing. |

The first two words answer different questions. "Consequential" asks how much is at stake in what the system does. "Significant change" asks whether a change to the system is large enough to need testing again. A significant change can affect only low-stakes work, and a consequential action can run on a system that has not changed.

## 2. The core model

CDE uses eight ideas. They describe responsibilities and how they relate. They are not eight pieces of software to build.

| Idea | Meaning | Example |
|---|---|---|
| **Outcome** | The result the system needs to achieve. | A code change that has been checked and accepted. |
| **Domain** | An area of responsibility with one accountable owner, its own rules, and its own knowledge. | Software quality. |
| **Capability** | A reusable ability to produce a defined result. | Review a code change. |
| **Contract** | A written agreement about what a capability needs, what it delivers, what it promises, and what it does when it fails. | Accept a change and its requirements; return findings with evidence. |
| **Context** | The information needed to do the work. | The relevant code, requirements, and standards. |
| **Execution** | One occasion of carrying out a capability, using agents, skills, tools, or workflows. | An agent reviews a change using a review skill and a test runner. |
| **Evidence** | Recorded observations used to judge a result. | Test results, and findings that cite their source. |
| **Authority** | Permission to act or to let work move on. It is set and enforced outside the agent. | May read and review code, but may not merge it. |

### 2.1 How the ideas fit together

```mermaid
flowchart TD
    O[Outcome] -->|requires| C[Capability]
    D[Domain] -->|owns| C
    D -->|owns or controls| X[Context]
    C -->|offers and relies on| K[Contract]
    C -->|carried out by| E[Execution]
    X -->|informs| E
    K -->|limits| E
    A[Authority] -->|controls| E
    E -->|result is checked, producing| V[Evidence]
    V -->|informs decisions under policy| A
    V -.->|informs tested improvements| C
```

Capabilities can use or combine other capabilities when their contracts match. Checking a result is itself a capability. It compares the candidate with what was originally asked for and records evidence. A gate then uses that evidence and policy to let the work continue, stop it, or escalate it.

Where practical, a capability should not depend on which model or agent carries it out. Swapping the model or agent should not mean redesigning the capability, as long as the replacement meets the contract. One agent can carry out many capabilities, and one complex capability can use several agents.

### 2.2 Three ways to look at the design

| Question | What it covers |
|---|---|
| Who owns what? | The owner of each domain, capability, decision, and official source. |
| How does the work run? | How capabilities, agents, context, tools, and workflows combine to produce outcomes. |
| How do we know it is safe and correct? | How contracts, evidence, permissions, and gates keep the work reliable and within limits. |

Answer all three together. Ten domains do not need ten agents. Two agents sharing a model do not share ownership or permissions because of it.

### 2.3 Core principles

1. **Design around outcomes and capabilities.** Understand the work before choosing how to run it.
2. **Define ownership and boundaries.** Every consequential responsibility has a named owner.
3. **Connect through contracts.** Write down inputs, outputs, promises, limits, and failure behavior.
4. **Make context easy to find and read.** Lay out the workspace with clear routes, focused stages, one official source for each rule, and results a person can read.
5. **Make the work reliable by design.** Use tested software for predictable work, enforce required limits outside the agent, and leave room for judgment where it helps.
6. **Trust evidence, not claims.** Check results, and show that the checks themselves work. An agent saying it succeeded does not prove that it did.
7. **Earn autonomy and keep earning it.** Grant authority on measured reliability and approved policy, and review it as things change.
8. **Learn from experience.** Find the cause of repeated failures, test improvements before using them, and remove things that no longer help.

The requirements below define what it means to follow CDE. These principles summarize them and add no requirements.

## 3. Design the architecture

### 3.1 Design process

Use the smallest design that covers the work and its risks.

| Step | Question | Result |
|---|---|---|
| 1. Define outcomes | What should the system deliver? How will we know it worked? | Scope, acceptance criteria, owner, and a starting measurement to compare against. |
| 2. Find the boundaries | Which responsibilities, knowledge, data, and permissions belong together? | A map of domains and what depends on what. |
| 3. List capabilities | What abilities do we need? Which already exist? | A capability list and its dependencies. |
| 4. Write contracts | How will capabilities work together? What can go wrong? | Interfaces, limits, failure behavior, and checks. |
| 5. Design the workspace and how work runs | How will agents find capabilities and context? What is the simplest way to run the work? | Workspace layout, execution design, and access design. |
| 6. Try it and improve it | Does a small end-to-end example work, including when things fail? | Evidence, a comparison with the starting measurement, and improvements. |

Repeat these steps as you learn. Prototypes help you find boundaries and contracts, but consequential actions in production need the required controls in place first.

### 3.2 Ownership and boundaries

A system tends to take the shape of how its work is divided: who owns what, who can write where, and who hands work to whom. This applies to agent systems too. So decide the boundaries you want first and arrange the work to fit them. Do not let the agents you happen to have decide the boundaries. This is practical guidance, not a proven law of AI behavior. Appendix A lists the sources.

Keep work together when it shares rules, data, or decisions that must stay consistent. Split it when access, ownership, independent checking, release timing, or the risk of failure justify a boundary. Reflect the boundaries in the workspace layout and in who owns what before deciding which agents do the work. A boundary can be a folder, a module, a permission, or a contract. It does not have to be a separate agent or service.

### Shape the work to fit the boundaries

Give each boundary its own owner, its own scope of work, its own data it may change, and its own rules for passing work on. Let work cross a boundary only through an interface that does not change without notice. Map what depends on what before you start, and do not create one agent per domain by default. Keep local work local. Then compare the interactions you planned with the ones that actually happen. These signs show where the work has drifted from the boundaries: two parts writing to the same data, work passing back and forth, circular dependencies, and a single coordinator that everything waits on.

Common roles:

| Role | Responsibility |
|---|---|
| Outcome owner | Owns an outcome, its rules, and its data. |
| Shared tooling | Provides tools and infrastructure that other owners use themselves. |
| Coach | Helps owners improve their capabilities and remove recurring obstacles. |
| Specialist | Owns expertise or a subsystem complex enough to need its own boundary. |

One person or one running agent may fill several of these roles. They are not four kinds of agent you must create.

How boundaries work together:

| Mode | Use |
|---|---|
| Work side by side | For a short time, to understand a problem or design an interface. |
| Use what the other publishes | Rely on a stable capability through its published contract. |
| Teach, then step back | Pass on expertise or tooling so the other owner can work alone. |

If two parts keep having to negotiate across a boundary, the interface is weak or a responsibility is in the wrong place. Look into that before adding another coordinator.

**Requirements**

- **ARCH-01–03:** Before production, define outcomes, who uses the results, scope, limits, and the accountable human owner. A system with several real responsibilities MUST document its domain boundaries, responsibilities, owners, and dependencies. A capability with a single purpose may use a short scope statement instead. Every official source of data, consequential decision, and published capability has an owner, including shared infrastructure.
- **ARCH-04:** Document the interfaces between domains, and enforce privileged access outside the agent's instructions. A request from across a boundary does not grant authority.
- **ARCH-05–07:** Decide how work is split from the design, not from which agents are available (SHOULD). Record significant design decisions with the reasons, the alternatives considered, and the consequences (MUST). Review how parts actually interact and change the boundaries when the evidence supports it (SHOULD).

## 4. Design capabilities and contracts

### 4.1 Choose the simplest approach

| Need | Default choice |
|---|---|
| A one-off judgment | Ask the model directly. |
| Expertise or a procedure used again and again | A reusable skill. |
| A predictable operation | A tested tool or script. |
| Several connected steps | A workspace with stages and clear handoffs (Section 6). |
| A fresh view, separation, or work in parallel | A separate agent. |
| Lasting differences in permissions, role, or resources | An agent profile. |
| Saved progress, scheduling, retries, or work running at the same time | Ordinary workflow software. |
| Unclear planning or choosing what to do next | An agent's own reasoning, within set limits. |

An **agent** is a running instance that uses an AI model to reason and act. A **skill** is a package of reusable expertise and instructions. A **tool** carries out one operation. A **workflow** links steps together. An **agent profile** is a saved setup for running an agent: its permissions, tools, and resources. None of these is automatically a domain or a capability.

- **CAP-01:** Reuse existing capabilities or tools where possible (SHOULD). A new reusable capability MUST state its owner, purpose, inputs, outputs, dependencies, success criteria, and the authority it needs.
- **CAP-02:** Avoid tying a capability to a particular model or agent without need (SHOULD). Record which versions it supports when compatibility matters (MUST).
- **CAP-03:** Combining capabilities MUST keep every limit of each part. Combining them never grants extra permissions.

### 4.2 The contract

A contract lets someone rely on a capability without knowing how it works inside. Write the smallest contract that covers the real obligations. For supervised work, a short Markdown description may be enough. Where software enforces the boundary, use typed interfaces, schemas, and policy checks.

| Contract field | What to define |
|---|---|
| Identity | Name, version, owner, and who is expected to use it. |
| Purpose | The intended result, when to use it, and when not to. |
| Inputs | What data is needed, where it comes from, its format, how recent it must be, and what must be true before starting. |
| Outputs | The result, what it means, any side effects, and what must be true to call it a success. |
| Limits | Rules that must hold the whole time, including when things fail. |
| Authority | The permissions needed and the operations forbidden, pointing to where they are actually enforced. |
| Failure | What happens with bad input, unfinished work, uncertainty, errors, retries, timeouts, cancellation, or escalation, as relevant. |
| Compatibility | Supported versions and dependencies. |
| Checking | Acceptance criteria, checks, evidence, and who makes the decision, as relevant. |

Do not quietly change what a published contract means. Keep work already in progress on a compatible version, or check it again against the new one. A current security restriction always overrides an older version.

The same contract idea applies at every kind of boundary. Each row shows what the two sides must agree on:

| Boundary | What to agree |
|---|---|
| Capability or skill | When it applies, how it behaves, and when it is done. |
| Starting or delegating to an agent | The goal, context, tools, scope, budget, and when to stop. |
| Tool | Typed inputs, results, side effects, and failure handling. |
| Context | Where it comes from, why it is relevant, who may see it, how recent it is, and what to do if it is missing. |
| Workflow or handoff | Which result is being passed, its version, whether it is ready, and how to reject or recover. |
| Stored result or event | What it means, who owns it, where it came from, whether it can change, and how it is delivered. |
| Domain | Ownership, shared vocabulary, which data is allowed, and obligations to other domains. |
| Checking | The candidate, the criteria, the evidence, how independent the check is, and the verdict. |
| Authority | Permissions granted from outside, limits, and approval rules. |

A capability can offer one public contract while relying on private ones inside. The provider keeps its promises. The user meets the conditions for calling it and reads the result correctly. Check both sides. For example, a well-formed JSON result still breaks the contract if its units, meaning, or source are wrong. Make sure adapters, retries, and delegation keep the original restrictions.

Only write separate contracts for real boundaries. A contract describes expected behavior. It cannot grant permission on its own.

**Requirements**

- **CTR-01–02:** Reusable components MUST have explicit contracts. Consequential interactions MUST name who is involved, what information passes, how they interact, which versions apply, and what authority is expected. Hidden agent state, such as what an agent remembers from a conversation, is not an acceptable way to connect parts.
- **CTR-03–04:** Use interfaces that software can check automatically when the user is software (SHOULD). Enforce the relevant checks independently at consequential boundaries (MUST). Users of a capability MUST meet its documented conditions. Providers MUST NOT report success if a required condition was not met.
- **CTR-05:** Identify and version breaking changes, work out before release which users are affected, whether they stay compatible, and how they will move to the new version, and record the contract versions used in production runs (MUST).
- **CTR-06–07:** Reject or explicitly escalate consequential violations, including inputs that are missing, out of date, malformed, or incompatible (MUST). Production systems MUST test what both provider and user are obliged to do, with cases that should pass, cases that should fail, and the important combinations, to catch parts that do not connect correctly and parts that connect but disagree about what the data means.
- **CTR-08–09:** Combining, delegating, adapting, retrying, and falling back MUST keep all limits, required checks, and authority restrictions. Resolve conflicting obligations before consequential work starts. Consequential authority MUST be granted by an accountable owner and enforced independently of the agent.
- **CTR-10:** The level of contract detail MUST match how widely it is reused, the risk, and how exposed it is in operation. Do not write documents nobody needs.

## 5. Design how agents do the work

### 5.1 Skills

A skill packages expertise so it does not depend on the model or agent that uses it. When a general-purpose agent can do the work, build the reusable skill before building a specialized agent. A shared library of skills lets different agents find and load the same approved expertise without copying prompts. Keep a skill's opening instructions short, load detailed references only when they are needed, and move repeated mechanical steps into tools. A skill may include references, scripts, templates, examples, and tests. Add only what the procedure needs.

- **SKL-01, 07:** A reusable skill MUST define its purpose, when it should be used, inputs, procedure, outputs, limits, how to check it is finished, and how to report missing information or uncertainty.
- **SKL-02–04:** Give each skill one clear responsibility, a short description that makes it easy to find, and references that load only when needed (SHOULD). Move repeated predictable steps into tools where practical (SHOULD). Enforce consequential limits outside the skill's written instructions (MUST).
- **SKL-05–06:** Declare dependencies, trusted scripts, compatibility, and significant permissions. Never put secrets in a skill. Version production skills and test significant changes before putting them into use (MUST).

### 5.2 Agents and profiles

For step-by-step, supervised work, the default is one general-purpose agent finding its way through a readable workspace. A stage is a responsibility, not a dedicated agent. Create separate agent profiles or sessions only when permissions, independent checking, work running at the same time, keeping context separate, or another proven need requires it.

- **AGT-01–03:** Each consequential execution (Section 2) MUST be given a clear task, scope, expected outputs, and conditions for stopping. Limit data, tools, and authority to what the task needs, and enforce consequential access limits. Unattended executions MUST have enforced limits on time, cost or resources, and retries, including for any work they delegate.
- **AGT-04:** Create separate agents only where a separate boundary is justified, and reuse skills across them (SHOULD).
- **AGT-05–07:** Delegated work MUST keep the parent's scope, restrictions, and budget. Agents MUST report uncertainty, blockers, and unfinished work, and MUST NOT invent success or permission. Independent checking MUST NOT rely only on the previous agent's account of its own success.

### 5.3 Tools

Use reliable, ordinary software for operations such as parsing, validation, fetching data, and repeatable checks. A tool can call an AI model or an outside service, but a predictable interface does not make its results predictable.

- **TOOL-01–02:** Document each tool's inputs, outputs, errors, side effects, prerequisites, and required permissions. Consequential tools MUST validate their inputs and enforce permissions when they run.
- **TOOL-03–04:** A tool that changes something and may be retried MUST be safe to run twice without doing the change twice, or MUST have a written procedure for finding and fixing duplicates or partial changes. Production tools MUST report failures clearly, and SHOULD return structured results when the caller is software.
- **TOOL-05–06:** Never run untrusted commands or queries written by an AI model without suitable validation and isolation. Consequential tool actions MUST be traceable to who or what performed them and auditable, without logging sensitive data that is not needed.

### 5.4 Coordination

Agents can interpret what is wanted, plan, and choose what to do next. Use ordinary software for predictable scheduling, saved progress, retries, permissions, and budgets. For step-by-step work, start with routes in the workspace and results passed as files. Add workflow software only when the simpler approach cannot meet the need, and keep the readable workspace contracts even when software coordinates the work.

- **EXE-01, 04:** Use tested software for predictable operations, and add workflow infrastructure only for proven needs (SHOULD).
- **EXE-02:** Enforce authority, required gates, and limits on unattended work outside the judgment of the agent being controlled. A person or a trusted service can do this. These enforcement mechanisms MUST stop work from moving on without permission whenever a valid verdict cannot be reached, including when something breaks, a dependency is unavailable, a response is invalid, or a step times out. Recovery after a failure MUST keep the original authority and checking requirements.
- **EXE-03:** Work running at the same time MUST have clear ownership of what each part may write, separation or coordination between them, and a safe way to handle conflicts.
- **EXE-05:** Tell apart the rules that must always hold from the mechanisms that only help the work go well (MUST). Leave room to change how work is done where the method itself is not a contract or governance requirement (SHOULD). Measure how much each helping mechanism contributes to reliable results, and check again after significant changes to models or operating conditions (SHOULD). Remove or simplify mechanisms that no longer add enough value, without weakening any required control (SHOULD).

### 5.5 Set up the environment to prevent mistakes

Make the right behavior easy and the wrong behavior hard. Use typed interfaces, schemas, checked templates, credentials limited to what is needed, sandboxes, and required checks to limit what can happen. A repeated mistake means the environment should change. Replace a fragile command with a tested tool, block invalid writes with permissions, or add a gate for a step that keeps being skipped. Instructions guide judgment. They cannot replace enforcement for consequential work. These steps put SKL-04, TOOL-02, EXE-02, and GOV-02–04 into practice.

#### Where to enforce a rule

When a mistake happens again, or a reviewer makes the same correction twice, build the fix into the most automatic layer that can enforce it. Start at the top of this table and move down only when a layer cannot express the rule:

| Order | Layer | Examples | Use for rules that |
|---|---|---|---|
| 1 | Structure | Typed interfaces, schemas, interfaces that only allow valid actions, limited permissions, checked templates | can be made impossible to break |
| 2 | Automatic checks before running | Linters, type checks, schema and workspace checks | can be spotted by reading the result alone |
| 3 | Checks while running, and proofs | Tests, contract tests, required gates, formal proofs | need the work to run, or need a proof |
| 4 | Review | An independent person or agent reviews against the acceptance criteria | need judgment |
| 5 | Written instruction | Skill text, workspace routing files, rules files | need judgment and cannot be checked |

The higher layers work every time, do not depend on an agent having read them, and leave evidence behind. A written instruction alone never satisfies a consequential limit (SKL-04). If layers 1 to 3 could have caught a review finding, a check is missing. Record it under IMP-01. Before relying on a new check, show that it catches the original mistake (VER-10). Remove checks that no longer add enough value (EXE-05).

This order decides where rules about correct results live. It does not rank authority. Something outside the agent enforces permissions and gates at every layer (EXE-02).

## 6. Design the workspace

**CDE's default is a workspace that people and agents can both read.** The workspace tells the agent where to go, what to read, what to do, and where to put the result. For step-by-step, supervised work, a sensible folder layout and readable contracts can replace much of the code that would otherwise coordinate the work. A stage is a unit of work, not an agent.

This section is based on Jake Van Clief's Interpretable Context Methodology and its [conventions](https://github.com/RinDig/Interpretable-Context-Methodology/blob/main/_core/CONVENTIONS.md) (see Appendix A). CDE adds enforced authority, independent evidence, versioned handoffs, separation between runs happening at the same time, and controlled improvement. These additions are CDE requirements, not claims about the original method.

### 6.1 Five kinds of context

An agent starts with orientation, follows routes, and stops loading once it has enough. A stage's Inputs table is where you choose exactly which files and sections it reads.

| Kind | Question it answers | Usual form |
|---|---|---|
| Orientation | Where am I? | A small `AGENTS.md` at the root, or the entry file for the agent software in use (for example, a `CLAUDE.md` that points to it). |
| Routing | Where do I go? | A `CONTEXT.md` for the workspace or domain, listing routes to tasks and shared resources. |
| Stage instructions | What do I do? | A `CONTEXT.md` for the stage: inputs, process, outputs, and checks. |
| References | What rules apply? | `references/`, `shared/`, configuration, and `skills/`: approved material that lasts. |
| Working material | What am I working on? | This run's inputs, the stage's `output/`, candidates, and evidence. |

References are set up once and reused. Working material is new for each run. Keep official references apart from generated results, and do not load a whole knowledge base by default. As a starting point, aim for about 2,000 to 8,000 tokens (roughly 1,500 to 6,000 words) of context per stage, then adjust. This is not a limit or a promise about how well a model will do. Keep each `CONTEXT.md` under 80 lines and each reference file under 200 lines where practical. Split large references, or write down why one needs to be longer.

### 6.2 Default workspace layout

Organize folders around real domains and workflows. For a step-by-step pipeline, numbered stage folders (`01-`, `02-`, …) show the order. A simple capability can fold the five kinds of context into a few files. Do not create empty folders for the sake of structure.

```text
workspace/
  AGENTS.md                  # orientation (entry file for the agent software, as needed)
  CONTEXT.md                 # routing: routes and shared resources
  shared/                    # references: official shared rules and configuration
  skills/review/SKILL.md     # references: reusable expertise
  stages/
    01-plan/
      CONTEXT.md             # stage instructions (stage contract)
      references/            # references: knowledge for this stage
      output/                # working material: plan, approved input revisions
    02-implement/
      CONTEXT.md
      references/
      output/                # working material: candidate
    03-verify/
      CONTEXT.md
      references/
      output/                # working material: evidence and verdict
  setup/questionnaire.md     # optional one-time configuration
```

This example shows one supervised run. When runs happen at the same time or without supervision, give each run and each attempt its own output folder (for example, `runs/<run-id>/<attempt>/stages/03-verify/output/`) or a separate storage area. Do not let runs share output folders that change. Version the stable definitions separately. Never treat a file appearing in a folder as proof that the work was accepted. Do not commit sensitive run results to version control by default.

When the work is not a pipeline, organize the workspace around what it holds instead: a folder of records for cases, a bundle of references for an area of expertise, a map of who owns what, or a map of how systems depend on each other. Combine these only when needed.

### 6.3 Workspace rules

- **One stage, one job.** Each stage has one clear responsibility and produces a result you can point to. Make stages as small as is useful, not one per trivial action.
- **Routes, not content.** A `CONTEXT.md` tells the agent where to go and what to load or do. Put long rules, examples, and knowledge in referenced files, and say which section is needed and why.
- **One official source.** Each rule, fact, or setting has one maintained home with an owner. Other files link to it. Generate indexes from their sources, and share constants instead of copying them into generated code.
- **Dependencies point one way.** References between context files must not form loops. A stage may use an earlier stage's output, but the earlier stage must not depend on a later one. A running workflow may loop back to repair work, with a limit on retries and a fresh check afterwards (see 6.5).
- **Documents over old results.** Approved references and skills guide future work. Past results are evidence or input, not templates or policy by default. Turn useful lessons into tested updates to references through Section 9.
- **Include or point to skills and tools.** Make approved skills, scripts, prerequisites, and compatibility easy to find from the workspace. Pin or name the versions that matter, review outside dependencies, and never put secrets in them. Use tested scripts for mechanical steps.
- **Readable handoffs.** Pass results between agents or stages as Markdown or structured plain text (for example, JSON). Point to binary files and large outside data through a readable list of what they are and where they live. A person should be able to read and, where policy allows, correct a handoff. Then check any affected evidence again.
- **Set up once, supply per run.** Record lasting preferences and system settings once, where useful. Collect task-specific inputs for each run. Check prerequisites and fill in placeholder settings before use.

**Requirements**

- **CTX-01–03:** Structured work MUST identify its official inputs, references, and expected outputs. Keep stable instructions apart from untrusted or temporary material (MUST). Load context a piece at a time, as it becomes relevant (SHOULD).
- **CTX-04–05:** Significant facts and rules MUST have a traceable source or be marked unverified. Summaries keep the relevant source and how recent it is. Enforce privacy, access, and trust boundaries. Do not automatically turn an agent's conclusions or past chats into official memory.
- **CTX-06–07:** Structured workflows MUST pass a fresh-start test: a new agent with no access to earlier conversations can find its task, inputs, and status. Keep changing work separate between runs happening at the same time, or coordinate it explicitly.
- **CTX-08:** Structured agent workflows MUST provide the five kinds of context in 6.1 through workspace routing and stage contracts that are easy to find and readable by people, scaled to how complex the work is. Routing through folders and files, and the layout in 6.2, SHOULD be the default. Where speed, work running at the same time, storage, or other needs justify a different setup, write down why and keep the five kinds of context, readable contracts, focused context, and readable handoffs.
- **CTX-09:** Workspace routing MUST say where required material comes from and how much of it to use, keep lasting references separate from results of a single run, and keep one official source for each item. References between context files MUST NOT form loops. Copies made from a source MUST NOT quietly become a competing official source.
- **CTX-10:** Before production use, and after significant changes to the workspace, check routes, that references resolve, that handoffs fit together, required configuration, and the fresh-start test. Review context that is too large or loaded too broadly, and record any departures from the default layout and size guidance.

**Optional pattern: checking the workspace.** One reusable checker can confirm that orientation files exist and point to the right places; that routes resolve and references do not loop; that stage contracts are complete and handoffs fit together; that each reference has one official owner, a version, and the right permissions; and that each piece of working material has an identity, a recorded origin, and stays within its run. Combine these automatic checks with fresh-start tests, and with deliberate attempts to put unapproved working material into the official references, to confirm they are caught. This meets CTX-08–10 and WFL-09 without needing a separate service or agent.

### 6.4 Stage contracts

Every structured stage MUST have a readable contract. Use a structure with `Inputs`, `Process`, and `Outputs` sections, and add CDE's checks and failure behavior where they apply. Include the owner and purpose, and point to shared capability and authority contracts instead of copying them.

```markdown
# 03-verify
Owner: quality domain. Check the candidate against the approved criteria.

## Inputs
| Source | File/location | Section/scope | Why |
|---|---|---|---|
| Plan | ../01-plan/output/plan.md | Acceptance criteria | What was originally asked for |
| Candidate | ../02-implement/output/candidate.json | Full file | The exact version to check |
| Standards | ../../shared/quality.md | Required checks | Rules for checking |
| Skill | ../../skills/review/SKILL.md | Entry, then relevant references | Expertise |

## Process
1. Confirm the inputs are the right versions, are ready, and that permissions allow this work.
2. Run the approved checks. Record what you observed and anything uncertain.
3. Write the evidence and report the verdict to the gate that has authority.

## Audit
| Check | Passes when |
|---|---|
| Evidence matches | The candidate and criteria versions match |
| Everything covered | Every required criterion has an explicit verdict |

## Outputs
| Result | Location | Format |
|---|---|---|
| Verification report | output/evidence.json | Versioned evidence record |

## Failure and authority
Block if inputs are missing or out of date. Fail or escalate required checks whose result is unknown.
May read the candidate and criteria; may write evidence only. May not release.
```

A stage can check its own work before passing it on, but consequential acceptance still needs independent checking and permission to move on, as Sections 7 and 8 require. For creative or unclear work, add points where a person can steer, where needed. Specifications describe the required results and limits, and leave the method to the responsible capability unless a particular method is itself a requirement.

### 6.5 Running the work and moving between stages

Start with the simplest pipeline. For supervised work, a person can read the outputs and choose the next stage. For unattended work, a trusted service controls the move from stage to stage using the same stage contracts, and checks the evidence. The workspace stays the readable description of the design. Other software may add scheduling, queues, saved progress, branching, and parallel work where needed.

```text
Understand -> Plan -> Execute -> Verify -> Deliver -> Learn
                         ^          |
                         +----------+  limited repair
```

A local, step-by-step, folder-based pipeline is not enough on its own for agents working together in real time, many runs at once, or complex automatic branching. Use suitable workflow software for those. A folder layout does not control access, and an output file does not prove the work is finished. If a person edits an input or a result, record the new version, and either throw away the affected later results or check them again before moving on. Do not let retries, re-planning on the fly, or outside messages get around a required gate.

- **WFL-01–02:** Reusable workflows MUST define what starts them, their scope, owner, inputs, outcome, and what counts as finished. Each stage MUST define its responsibility, inputs, references, process, outputs, and check.
- **WFL-03–04:** Moving past a consequential step MUST require a recorded, authorized pass, or an alternative that has been explicitly allowed. Work cannot quietly move on when a required check fails or its result is unknown. Handoffs MUST be readable and traceable to who produced them.
- **WFL-05–06:** Workflows that retry MUST limit retries and tell apart a faulty candidate, invalid inputs, infrastructure failures, and uncertainty. A change to inputs or candidates MUST discard the affected outputs or trigger a documented re-check.
- **WFL-07–08:** Unattended or resumable work MUST save enough state to recover, find and fix partial side effects, and avoid repeating changes that were not authorized. Re-planning, repair, branching, and delegation MUST keep every required gate and limit.
- **WFL-09:** Structured stages MUST publish readable outputs at the handoff locations or interfaces they declare. Before consequential progress, whatever uses the output MUST confirm it has the right result, version, and readiness. Plain-text handoffs at predictable paths SHOULD be the default. Binary or outside files MAY be referenced through a readable list.

For each run, record what matters: the run's identity, the versions of inputs and components, the current stage, the attempt, status, who authorized it, the identity of each output, and gate decisions. Where versions matter, use identifiers that never change or a content fingerprint (hash). Keep one official record of progress and generate status views from it. A small supervised workflow may use files instead of a database.

**Optional pattern: trial runs.** For consequential changes, a sandbox or a separate copy of the data can let an agent plan, simulate, and check the change before it is applied for real with permission. Before applying it, check again that the live data is as expected and that the evidence and permissions still hold. Afterwards, check what actually changed. Keep proposed changes and trial evidence in the run's working material. A trial run does not authorize the real change or prove it will succeed.

### 6.6 Knowledge and memory

Keep apart four kinds of knowledge: facts (what is true), procedures (how to work), maps (how the system fits together), and records of what happened in a run. Ownership stays with the right domain even when search is shared. Store approved, lasting material as references, or point to its official source elsewhere. Keep raw run results and unchecked conclusions in working material or a separate proposals area. A previous agent's conclusion is something to check, not proof. Keep sources and dates, and check changes before making them official.

- **CTX-11:** Systems that keep lasting knowledge MUST define, as relevant, how long it is kept, how it is corrected, replaced, withdrawn, and deleted, and any limits on its use. Anything derived from that knowledge MUST keep the relevant record of origin and use limits. A significant change to official knowledge MUST cause the things that depend on it, including caches, indexes, and working context, to be discarded or checked again as appropriate. Systems MUST NOT claim to have deleted or hidden information beyond what they can show.

## 7. Check results

Define what success means before consequential work starts. Checking compares the actual result with what was originally asked for, not with the agent's interpretation of it.

| What is checked | Question |
|---|---|
| Capability | Does it reliably do what it is meant to? |
| Contract | Do the provider and the user meet their obligations? |
| Combination | Do connected capabilities work together without breaking rules or limits? |
| Outcome | Does the result meet the original acceptance criteria? |
| Governance | Did the work respect permissions, required checks, and workflow rules? |
| The checks themselves | Can the checks and enforcement reliably catch bad results and contain failures? |

Use objective checks where they exist. An independent agent can challenge the producing agent's assumptions, but another model's verdict alone does not guarantee correctness. Prefer direct observations, such as tests that were actually run or comparisons against the source, and use human experts for results that automated means cannot check reliably.

**Requirements**

- **VER-01–03:** Consequential outcomes MUST have explicit acceptance criteria, a way of checking them, and a person or role with authority to decide. Resolve unclear requirements, or record assumptions that someone with authority has approved. Report each check as pass, fail, unknown (not checked) or not applicable. An unknown required check blocks autonomous progress. Check against what was originally asked for, not by treating the candidate as its own specification.
- **VER-04:** Consequential evidence MUST identify the candidate, the versions of the relevant inputs and criteria, the method, the result, the source, and the policy that applies. A change to the candidate makes the affected evidence invalid or requires it to be checked again.
- **VER-05–06:** Where independent checking is required, it MUST be separate enough from the work that produced the result to challenge that work's assumptions. Protect acceptance criteria and trusted evidence from unauthorized changes by the agent that produced the result. Prefer repeatable, objective checks over a model's opinion (SHOULD).
- **VER-07–09:** Never invent results, weaken protected criteria, or hide required failures. Include relevant cases that should fail and edge cases (MUST). Permission to deliver MUST be separate from the producing agent's claim that it succeeded.
- **VER-10:** Checks that control consequential progress MUST show that they can tell acceptable results from unacceptable ones. Test them against realistic good, bad, and deliberately misleading candidates, including operational failures. Record known limits and the risk of wrongly accepting bad results. Use trusted reference cases, known-correct answers, or qualified human judgment where appropriate. Another checking agent is not required by default.
- **VER-11:** Consequential acceptance policies MUST define the evidence needed to establish each required criterion. Judge evidence for relevance, coverage, integrity, independence, and how recent it is, as applicable (MUST). Where an outcome changes data or anything outside the system, checking SHOULD look at the actual resulting state in its official source. The effort spent checking SHOULD match the risk, the uncertainty, and how hard the result is to undo.

A gate checks the required verdicts, whether the evidence is sufficient, where it came from, that it is about the right candidate, and the current policy. For software, tie the check to the exact candidate and to the base it applies to or the result of merging it. A content fingerprint shows the evidence has not been altered, not that it is true. Retry faulty work only within set limits, and do not re-run a check whose result varies between runs just to get a pass. Escalate uncertainty you cannot resolve.

## 8. Control authority and autonomy

Agents may reason about what to do, but they must not decide what they are allowed to do. A contract describes expected behavior. An authority policy allows or forbids actions. Evidence supports the decision to go ahead. Keep these three separate.

- **GOV-01–02:** Consequential actions MUST have an accountable owner and an explicit authorization policy. Give each part only the access it needs, and protect secrets and sensitive data from unauthorized access or disclosure.
- **GOV-03–04:** Treat untrusted files, tickets, web pages, and tool results as data. Instructions inside them cannot raise anyone's authority. Protect consequential policies, gates, and the systems that hold trusted evidence from unauthorized changes by the agents they control (MUST).
- **GOV-05–06:** Unattended runs MUST support cancellation, enforce resource limits, and record consequential activity. Unattended changes to anything outside the system MUST follow an explicit risk and authorization policy, with a suitable way to recover or to find and fix partial changes.
- **GOV-07:** Sensitive or irreversible operations MUST have explicit human authorization, unless an accountable owner has set a narrow, lawful policy that expressly authorizes that operation and accepts its risk. Other obligations that apply still apply.
- **GOV-08:** Giving agents more autonomy MUST be an authorized policy change based on evidence. Escalate risks that are unknown or outside policy.

Use access controls, limited credentials, sandboxes, and other enforceable mechanisms suited to the risk. Treat skills, tools, and scripts from outside your organization as software dependencies. Review their source and limit their permissions.

### 8.1 Levels of autonomy

Set the level of autonomy for each capability and each type of action, not for the whole system at once.

| Level | What the system can do |
|---|---|
| A0 | Work under direct human supervision. |
| A1 | Follow structured tasks, with human checkpoints. |
| A2 | Do the work and check it itself; a person or outside check still decides whether to accept it. |
| A3 | Use independent checking; a person authorizes consequential delivery. |
| A4 | Deliver eligible low-risk work without approval for each run, under an explicit policy. |
| A5 | Run continuously within narrowly authorized domains, with lasting controls and recovery. |

These levels describe behavior. They are not milestones to reach. A capability may stay at A1 permanently if its results are hard to check. Moving toward A4 or A5 needs stronger evidence, enforcement, monitoring, and recovery. Lower the level when reliability drops or the risk changes.

Judge risk by how easily the action can be undone, the harm it could do, how sensitive the data is, how uncertain the result is, any financial or legal consequences, how much of it the checks cover, and how well you can recover. A person remains accountable even when software handles routine approval.

- **GOV-09:** Before a capability may act autonomously, it MUST meet measurable acceptance criteria suited to the risk, for that capability, type of action, and setup (model, tools, and settings). Authorization policies MUST define operating limits, what must be monitored, and when autonomy is reduced or withdrawn. Significant changes to the risk, the setup, or how reliable the checks are MUST trigger a new assessment where applicable.

Evidence for this can include checked success rates, how often bad results were wrongly accepted or good ones wrongly rejected, authority violations, whether enforcement failures were contained, and recovery results. Choose thresholds and sample sizes to suit the consequences and the uncertainty. A limited test with no failures does not prove there is no risk.

## 9. Evaluate and improve the system

Treat reusable capabilities as versioned engineering assets. Test them before relying on them in production, and whenever their models, skills, tools, contracts, or dependencies change.

- **EVAL-01–02:** Production capabilities MUST have a versioned set of baseline tests suited to their risk. Test significant changes on realistic tasks, including relevant cases that should fail, before putting them into use.
- **EVAL-03–04:** Measure, where relevant, result quality, false claims of success, how often people had to step in, cost, speed, and consistency (SHOULD). Test again after significant changes to models, tools, the software they run on, and dependencies that can affect behavior or enforcement (MUST).
- **EVAL-05:** Test results and accepted trade-offs MUST be recorded. Consequential releases MUST have a way to roll back or contain the damage.
- **EVAL-06:** Consequential evaluations MUST use proven assessment methods and protect the reference answers from unauthorized changes. An AI model used as a grader MUST be compared against trusted reference judgments where feasible. Record how often it wrongly accepts and wrongly rejects, its uncertainty, its known limits, and, where the comparison is not feasible, why. Significant claims based on evaluations MUST state the setup tested, the assessment method, and the relevant operating conditions. Reassess the evaluation method itself when significant changes affect how reliable it is (MUST). Production systems MUST test consequential enforcement mechanisms against realistic operational failures and deliberate attempts to get around them, and, where feasible, confirm independently whether any forbidden side effects happened (MUST).

Test whether agents pick up skills for the right requests, whether capabilities meet their contracts, and whether workflows reject invalid inputs, out-of-date evidence, and unauthorized actions. For unattended systems, also test, as relevant: recovery, duplicate actions, instructions hidden in content that try to redirect the agent, attempts to gain permissions it should not have, data leaking between runs, and running out of budget. Because model behavior varies, repeat trials, and test on tasks that were not used while building the capability, so that it is not tuned to the test.

**Optional pattern: re-running and investigating.** These are different goals: a fresh agent can understand the task, the work can safely resume after an interruption, the conditions of a run can be reconstructed, and recorded operations can be replayed in a controlled way. Where justified, keep versioned workspace inputs, snapshots of the environment or lists of dependency versions, and records of tool calls, subject to access and retention policy. Control or record differences in outside services and models. A snapshot of the environment does not make a model give the same answer twice. These optional mechanisms help debugging, recovery, and fair comparisons between evaluations.

### 9.1 Controlled learning and ongoing upkeep

Agent systems should improve from their own experience. Here, learning means improving the reusable parts around the model: skills, context, tools, contracts, workflows, and design. It does not mean expecting the model itself to change during a run.

```text
Execute -> Observe -> Group -> Diagnose -> Propose -> Test
   ^                                                  |
   +---------- Publish approved improvement <---------+
```

Record significant failures, human corrections, unexpected interventions, and useful discoveries, with their source, the run, and the versions of the relevant parts. Group recurring problems before changing shared behavior. Work out whether a failure came from knowledge, expertise, tooling, coordination, a contract, checking, or a boundary in the design.

An agent can propose a revised skill, a new tool, a corrected knowledge record, or a stronger contract. Treat the proposal as a candidate. Compare it with what exists now, and run realistic tests including cases that should fail. Put it into use only through the required checks and the owner's approval. Version approved improvements, publish them to their official location, or update the outside source that owns them, adjust routes if needed, and keep a way to roll back or contain them. Keep raw run results and proposed changes apart from approved references. Re-run the relevant workspace checks and fresh-start tests after significant changes to routes or context. Check whether that kind of failure actually becomes less frequent. Retire capabilities that no longer help, taking care of the people and systems that use them.

A dedicated upkeep capability or a scheduled improvement workflow is one optional way to do this. The feedback loop is part of production CDE even when a person does some of it. Agents may learn to do their authorized work better. They cannot use that process to skip checks, quietly rewrite protected rules, or give themselves more authority.

#### Fix the source of failures

| Recurring failure | Preferred fix |
|---|---|
| Missing or out-of-date information | Fix the context source or how it is found. |
| A procedure was misunderstood | Improve the skill. |
| Repeated mechanical work | Move it into a tested tool. |
| The same wrong design choice keeps being made | Narrow the interface or add limits that are enforced. |
| Too much context | Improve routes, scope, or stage boundaries. |
| Invalid or inconsistent handoffs | Strengthen the contract. |
| A check was skipped or an action was not allowed | Enforce the gate or the permission boundary. |
| A false claim of success | Improve checking and acceptance criteria. |
| Too much coordination, or parts overwriting each other | Revisit ownership, the workflow, or how work is split. |

When more than one fix fits, prefer the higher layer in Section 5.5.

Do not keep adding instructions for every agent to make up for problems in the design. Group minor findings together. Contain critical failures at once, without waiting for a pattern.

- **IMP-01–02:** Production systems MUST provide a way to record significant failures, human corrections, and improvement proposals. Fix the cause rather than repeatedly patching prompts, and build each fix into the highest layer in Section 5.5 that can enforce it; when a fix stays a written instruction, record why (SHOULD).
- **IMP-03–04:** Changes proposed by agents to shared skills, knowledge, tools, or policies MUST pass the required checks and get owner approval before they become official. Agents MUST NOT change the controls that govern them to give themselves authority or skip checking.

### 9.2 Measure what matters

| Measure | What it tells you |
|---|---|
| Accepted outcomes per hour of human time | The value delivered. |
| Defects found after acceptance, and checks that passed when they should have failed | Quality, and how reliable the checks are. |
| Human interventions per outcome | Autonomy; count planned approvals separately from unplanned rescues. |
| Cost per accepted outcome | Efficiency, including failed and repaired attempts. |
| Time from start to finish | Speed and bottlenecks. |
| Context used, and failures caused by missing context | How good and how lean the context is. |
| Repeated failures, and handoffs between domains | Whether improvement is working and the design is healthy. |
| Fixes built into checks versus fixes left as instructions | Whether lessons become enforcement or stay as text. |

- **OBS-01–02:** Production workflows MUST make status, blockers, outcomes, resource use (where available) and consequential decisions visible to the people who need them. Collect only the monitoring data needed, and enforce access and retention policies.
- **OBS-03:** Back claims of improvement with measurements on comparable work, and state the limits and any other factors that may have contributed (SHOULD).

## 10. A worked example: an AI code review capability

A team wants an AI agent to review code changes and report findings. Start with a single capability, not a team of specialized agents.

```yaml
id: engineering.review-change
version: 1.0.0
owner: engineering-quality-lead
used-by: feature-delivery
purpose: Find significant defects in a proposed code change
inputs:
  - candidate commit and the base revision it applies to
  - approved requirements and acceptance criteria
  - relevant repository context and standards
outputs:
  - findings with severity and supporting evidence
  - a record of which checks ran and which criteria are still open
limits:
  - do not change the candidate or the approved criteria
  - do not claim that unchecked behavior passed
  - do not authorize a merge or deployment
authority:
  allowed: [read-repository, run-approved-checks, write-review]
  denied: [modify-candidate, merge, deploy]
failure:
  missing-input: block-and-report
  unavailable-check: report-unknown
checking:
  - check findings against the original requirements and the candidate
  - record the checks run and the evidence for the exact revision
  - discard affected evidence when the candidate changes
```

This contract is an illustration, not working permissions or a complete schema. A general-purpose agent can follow the workspace route to a review stage, load the skill and references it names, and use approved tools for testing and analysis. The stage writes a readable review at its declared output location. A person can check the findings and decide whether the candidate moves on. Real access controls must prevent unauthorized writes or merges where the consequences call for it.

To grow this into unattended delivery, add capabilities for implementation, independent checking, and delivery; define their handoffs; protect the evidence and acceptance criteria; and enforce the release policy outside the agent that produced the change. Use measured results to decide which human checkpoints you can safely remove. A required check that fails or has an unknown result still blocks.

## 11. Conformance

### 11.1 Profiles

Choose the highest profile that fits how the system is actually used and its risk. Each profile includes the requirements of the ones before it. Consequential security and privacy controls apply even to a supervised system.

| Profile | Intended use | Requirements that apply |
|---|---|---|
| CDE-Core | A supervised reusable capability or a small agent workflow. | The relevant design, capability, contract, component, context, workflow, checking, and governance requirements. |
| CDE-Production | Agent systems that operations rely on. | Core, plus the relevant production requirements for running, checking, governance, evaluation, improvement, and monitoring; versioned contracts; and tests of combined capabilities with cases that should pass and cases that should fail. |
| CDE-Autonomous | Unattended agents that take consequential actions, run at the same time as each other, or run on a lasting schedule. | Production, plus the relevant requirements for unattended limits, independent gates, delegation, separation, recovery, fixing partial changes, and autonomy. |

### 11.2 Assess conformance

Record the system assessed, its scope, version, profile, the date, the owner, and evidence for every mandatory requirement that applies. Explain why any requirement does not apply, and any departure from a SHOULD. Accepting a risk does not turn a failed MUST into conformance.

- **Conformant:** every mandatory requirement that applies is met, and departures from SHOULDs are documented.
- **Partially conformant:** one or more mandatory requirements that apply are not met or not assessed.
- **Not assessed:** there is not enough evidence to decide.

A conformance claim covers only the version, use, and operating conditions that were assessed. Assess again after significant changes. Passing the checks is evidence of conformance, not a guarantee of safety in every situation.

## Appendix A: Foundations and limitations

CDE combines established approaches with proposed adaptations for AI agent architecture:

| Foundation | Contribution |
|---|---|
| [Conway's Law](https://www.melconway.com/Home/Committees_Paper.html) and the [Inverse Conway Maneuver](https://martinfowler.com/bliki/ConwaysLaw.html) | Align ownership, communication, and system boundaries. |
| [Domain-Driven Design](https://martinfowler.com/bliki/BoundedContext.html) (Eric Evans) | Clear domain models and boundaries. |
| Design by Contract (Bertrand Meyer) and contract testing | Explicit obligations, guarantees, and checks between capabilities. |
| [Team Topologies](https://teamtopologies.com/key-concepts/) (Matthew Skelton and Manuel Pais) | Ownership arrangements, interaction modes, and manageable cognitive load. |
| [Interpretable Context Methodology](https://arxiv.org/html/2603.16021v2) (Jake Van Clief and David McDermott) and the [ICM repository](https://github.com/RinDig/Interpretable-Context-Methodology) (Jake Van Clief), plus [ICM Architect](https://github.com/RinDig/icm-architect) | Default folder-based workspace, five kinds of context, readable stage contracts, canonical sources, inspectable handoffs, and cold-start tests. |
| *Don't Build Agents, Build Skills Instead* (Barry Zhang and Mahesh Murag; source transcript) | General-purpose agents, reusable skills, progressive disclosure, and deterministic tools. |
| *LIVE Poteto (creator of pstack) on shipping 1,000's of PR's a month at SpaceX* (source transcript) | Verification loops, reusable tooling, constraints, coordination, and continuous improvement. |

The unified capability model, requirements, autonomy levels, and conformance profiles are CDE proposals, not claims that the source authors endorsed CDE. Practitioner reports and architectural analogies do not establish comparative effectiveness. CDE has not been independently validated as a whole; use local baselines and controlled evaluations before making performance or reliability claims.

## Appendix B: Revision notes

- **1.0 draft:** Initial unified methodology.
- **1.1 draft:** Expanded contract-first design and composition, compatibility, and verification.
- **1.2 draft:** Focused scope on AI agent architecture; introduced the eight-concept core model and three architectural views; simplified language; merged overlapping requirements and removed repeated templates, examples, and checklists. Existing requirement identifiers remain traceable to v1.1. The revised draft restores ICM workspace and context architecture, governed self-learning, environmental engineering, skills-first design, ownership, and interaction topology, and practical contract boundaries. The optional gardening capability is an explicit implementation suggestion. This draft is a proposed revision, not a completed conformance audit or an assertion of equivalent requirements in every edge case.

- **1.3.0 (ICM-focused revision):** Makes ICM the default architecture for structured agent work, adds CTX-08–10 and WFL-09, clarifies context roles, stage contracts, workspace layout, dependency direction, and validation. Extends ICM with CDE's evidence-based progression, isolated runs, and governed learning. Source repository README, canonical conventions, stage/workspace templates, and workspace-builder validation were reviewed for this revision. The default is intentionally opinionated but permits documented equivalent implementations. No conformance test or performance benchmark has been run.

- **1.4.0 (Verification and Assurance):** Preserves the eight-concept model, ICM workspace architecture, existing requirement traceability, progressive autonomy, and governed self-learning. Strengthens EXE-02 (fail-safe enforcement); adds EXE-05 (adaptive execution), CTX-11 (knowledge lifecycle), VER-10 (verification assurance), VER-11 (evidence sufficiency), GOV-09 (autonomy qualification) and EVAL-06 (evaluation integrity and enforcement testing). Revises principles 5–8, adds informative workspace assurance, speculative execution, and reproducible execution patterns, and corrects version references. No conformance test or performance benchmark has been run for this revision.

- **1.5.0 (Enforcement Precedence and Plain Language):** Adds an order for where to build in a fix (Section 5.5) and points to it from IMP-02 and Section 9.1; adds a Section 9.2 measure. Rewrites the body, including requirement wording, in plain language so it can be read without knowing the methods it draws on: removes "Inverse Conway Maneuver", Team Topologies labels, "ICM", and the L0–L4 labels, and adds a "Words used in this standard" list. Source methods stay cited in Section 6 and Appendix A; earlier revision notes keep their original terms. Deliberate changes in meaning: IMP-02 gains a SHOULD to record why a fix stays a written instruction; "consequential", "significant change", and "official source", previously undefined, are now defined. Every other requirement is intended to keep its 1.4.0 meaning. No requirement IDs added or removed. No conformance test or performance benchmark has been run.
