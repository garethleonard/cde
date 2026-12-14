# Capability-Driven Engineering (CDE)

*A standard for designing reliable AI agent architectures.*

**Version:** 1.4.0 (Verification and Assurance)  
**Status:** Proposed standard  
**Scope:** AI agents, skills, tools, context, workflows and the systems that govern them.

## 1. The idea

Start with what the system needs to achieve. Identify the capabilities it needs, decide where responsibility belongs, and define how those capabilities work together. Only then choose the agents, models, skills and tools that perform the work.

Use AI where judgment is needed and conventional software where behavior can be defined reliably. Use **Interpretable Context Methodology (ICM)** to make the workspace itself a readable architecture: agents follow routing files, load scoped references and exchange inspectable artifacts. Engineer the environment so agents can reuse expertise and avoid invalid actions. Verify important results against evidence. Use operational experience to improve the system itself, and increase autonomy when demonstrated reliability and policy justify it.

**Shared intelligence. Distributed ownership. Contract-based communication. Evidence-based autonomy.**

CDE applies to a single reusable agent skill as well as a large autonomous agent platform. It does not require multiple agents, a particular model or a workflow engine. ICM is the default workspace architecture for structured agent work; use an alternative only when the requirements justify it (see Section 6). It is a proposed, vendor-independent methodology, not a certified or empirically proven industry standard.

### Reading the standard

**MUST / MUST NOT** means required or prohibited when applicable. **SHOULD** means the default; deviations require a documented reason and assessment of consequences. **MAY** means optional. In requirement bullets, unqualified imperatives describing mandatory obligations retain their original MUST or MUST NOT meaning. Examples and architectural illustrations are informative.

For brevity, requirement IDs omit the `CDE-` prefix (for example, `CTR-03` means `CDE-CTR-03`). Existing IDs retain traceability to their earlier versions; grouped IDs retain their original constituent identifiers. This text defines the proposed v1.4 obligations. Use the applicable historical version when auditing earlier conformance.

## 2. The core model

CDE has eight essential concepts. They describe responsibilities and relationships, not eight required software components.

| Concept | Meaning | Example |
|---|---|---|
| **Outcome** | The result the system needs to achieve. | A verified code change. |
| **Domain** | A clear area of responsibility with an accountable owner, rules and knowledge. | Software quality. |
| **Capability** | A reusable ability to produce a defined result. | Review a code change. |
| **Contract** | An agreement about what a capability needs, delivers, guarantees and does when it fails. | Accept a diff and requirements; return findings with evidence. |
| **Context** | The information needed to perform the work. | Relevant code, requirements and standards. |
| **Execution** | An instance of performing a capability using agents, skills, tools or workflows. | An agent reviews a diff using a skill and test runner. |
| **Evidence** | Recorded observations used to assess a result. | Test results and source-backed findings. |
| **Authority** | Permission to act or approve progression, controlled outside the agent's own judgment. | Read and review code, but do not merge it. |

### 2.1 How the concepts fit together

```mermaid
flowchart TD
    O[Outcome] -->|requires| C[Capability]
    D[Domain] -->|owns| C
    D -->|owns or governs| X[Context]
    C -->|provides and consumes| K[Contract]
    C -->|performed by| E[Execution]
    X -->|informs| E
    K -->|constrains| E
    A[Authority] -->|governs| E
    E -->|candidate checked by verification| V[Evidence]
    V -->|supports decisions under policy| A
    V -.->|informs evaluated improvements| C
```

Capabilities can call or combine other capabilities through compatible contracts. Verification is itself a capability; it checks the candidate against the original intent and produces evidence. A gate is a decision mechanism that uses evidence and policy to allow, block or escalate an action.

A capability is independent of its execution identity wherever practical. Changing the model or agent should not require redesigning the capability if the replacement satisfies its contract. A single agent can perform many capabilities; a complex capability can use several agents.

### 2.2 Three architectural views

| View | What it describes |
|---|---|
| Ownership | Who owns each domain, capability, decision and source of truth. |
| Execution | How capabilities, agents, context, tools and workflows combine to achieve outcomes. |
| Assurance | How contracts, evidence, permissions and gates keep execution reliable and within scope. |

Design these views together. Ten domains do not necessarily require ten agents. Sharing a model does not mean sharing ownership or access permissions.

### 2.3 Core principles

1. **Design around outcomes and capabilities.** Choose execution mechanisms only after understanding the work.
2. **Define ownership and boundaries.** Every consequential responsibility has an accountable owner.
3. **Connect through contracts.** Make inputs, outputs, obligations, constraints and failures explicit.
4. **Make context interpretable with ICM.** Organize the workspace around readable routes, scoped stages, canonical references and inspectable outputs.
5. **Engineer reliable execution.** Use tested software for predictable work, enforce mandatory constraints externally and preserve flexibility where appropriate.
6. **Establish trust through evidence.** Verify outcomes and demonstrate the reliability of verification mechanisms. An agent's claim of success is not proof that it succeeded.
7. **Earn and retain autonomy.** Grant authority through measurable reliability and authorized policy; reassess whether it remains justified.
8. **Improve the system through experience.** Diagnose recurring failures, evaluate improvements before promotion and retire mechanisms that no longer provide value.

The detailed requirements below define conformance. These principles summarize them rather than adding another set of requirements.

## 3. Design the architecture

### 3.1 Design process

Use the smallest design that describes the work and its risks.

| Step | Question | Output |
|---|---|---|
| 1. Define outcomes | What value should the agent system deliver? How will we know it succeeded? | Scope, acceptance criteria, owner and baseline. |
| 2. Discover boundaries | What responsibilities, knowledge, data and permissions belong together? | Domain and dependency map. |
| 3. Identify capabilities | What abilities do we need? Which already exist? | Capability list and dependencies. |
| 4. Define contracts | How will capabilities interact? What can go wrong? | Interfaces, limits, failure behavior and checks. |
| 5. Design the workspace and execution | How should agents navigate capabilities and context? What is the simplest execution mechanism? | ICM workspace, execution and access design. |
| 6. Validate and evolve | Does a small end-to-end example work, including failures? | Evidence, baseline comparison and improvements. |

This is iterative. Prototypes can help discover boundaries and contracts, but consequential production actions require the applicable controls before use.

### 3.2 Ownership and boundaries

DDD, Conway's Law and Team Topologies inform CDE's approach: group related rules and responsibilities, and arrange ownership and communication to support the intended architecture. Applying the Inverse Conway Maneuver to agent execution is a design heuristic, not a proven law of AI behavior.

Keep work together when it shares rules, data or decisions that must remain consistent. Separate work when access, ownership, independent verification, release cycles or failure risks justify a boundary. Reflect domain boundaries in workspace routing and ownership before assigning agent identities. A boundary can be a folder, module, permission scope or contract; it need not be a separate agent or service.

### Apply the Inverse Conway Maneuver

Start with the boundaries you want the system to have. Arrange agent execution scopes, ownership, writable state, delegation and information flow to reinforce those boundaries. Map the existing dependencies first; do not create an agent per domain by default. Keep local work local and expose stable interfaces for work crossing a boundary. Compare intended and actual interactions, especially shared writes, repeated handoffs, dependency cycles and coordinator bottlenecks.

Adapt Team Topologies to responsibilities in agent systems:

| Ownership arrangement | Responsibility |
|---|---|
| Domain-aligned | Own a coherent outcome, its rules and state. |
| Platform | Supply shared, self-service tools, execution and infrastructure. |
| Enabling | Help domains improve their capabilities and remove recurring obstacles. |
| Specialist | Own complex expertise or subsystems that justify a separate boundary. |

One person or runtime may fulfill several of these responsibilities. They are not four required agent types. Define how boundaries interact:

| Interaction mode | Use |
|---|---|
| Collaboration | Temporarily work together to discover a problem or interface. |
| X-as-a-service | Consume a stable capability through its published contract. |
| Facilitating | Transfer expertise or tooling so a domain can work independently. |

Repeated cross-boundary negotiation indicates a weak interface or misplaced responsibility. Investigate before adding another coordinator.

**Requirements**

- **ARCH-01–03:** Before production, define outcomes, consumers, scope, constraints and accountable human ownership. Systems with multiple meaningful responsibilities MUST document domain boundaries, responsibilities, owners and dependencies; a single-purpose capability may use a short scope statement. Give each authoritative state, consequential decision and published capability an owner, including shared infrastructure.
- **ARCH-04:** Document cross-domain interfaces and enforce privileged access outside agent instructions. A request across a boundary does not grant authority.
- **ARCH-05–07:** Derive execution boundaries from the architecture rather than available agents (SHOULD). Record significant design decisions, rationale, alternatives and consequences (MUST). Review observed interactions and revise boundaries when evidence supports a change (SHOULD).

## 4. Design capabilities and contracts

### 4.1 Choose the simplest mechanism

| Need | Default choice |
|---|---|
| One-off judgment | Direct prompt. |
| Repeated expertise or procedure | Reusable skill. |
| Predictable operation | Tested tool or script. |
| Several connected activities | ICM workspace with stages and explicit handoffs. |
| Fresh judgment, isolation or parallel work | Separate agent execution. |
| Persistent differences in permissions, role or resources | Agent profile. |
| Durable state, scheduling, retries or concurrency | Conventional orchestrator. |
| Ambiguous planning or task selection | Agent reasoning within defined limits. |

An **agent** is a running instance that uses model reasoning to perform work. A **skill** packages reusable expertise and instructions. A **tool** performs an operation. A **workflow** combines activities. An **agent profile** defines a reusable execution setup. None of these is automatically a domain or a capability.

- **CAP-01:** Prefer existing capabilities or tools (SHOULD). New reusable capabilities MUST declare owner, purpose, inputs, outputs, dependencies, success criteria and applicable authority.
- **CAP-02:** Avoid unnecessary coupling to models or agents (SHOULD); record supported versions when compatibility matters (MUST).
- **CAP-03:** Composition MUST preserve constraints; combining capabilities never grants extra permissions.

### 4.2 The contract

A contract makes a capability dependable without requiring its consumer to understand how it works internally. Write the smallest contract that captures the real obligations. A short Markdown declaration may suffice for supervised work; machine-enforced boundaries need suitable typed interfaces, schemas and policy checks.

| Contract field | What to define |
|---|---|
| Identity | Name, version, provider/owner and expected consumers. |
| Purpose | Intended outcome, when to use it and exclusions. |
| Inputs | Required data, source, format, freshness and conditions that must hold before execution. |
| Outputs | Result, meaning, side effects and conditions required to claim success. |
| Constraints | Rules that must hold throughout execution, including failure paths. |
| Authority | Required permissions and prohibited operations; reference the actual enforcement policy. |
| Failure | Invalid input, incomplete work, uncertainty, errors, retry, timeout, cancellation or escalation as applicable. |
| Compatibility | Supported versions and dependencies. |
| Verification | Acceptance criteria, checks, evidence and decision owner as applicable. |

Do not silently change the meaning of a published contract. Pin in-flight work to compatible versions or revalidate it; current security restrictions override version pinning.

Apply the same contract model at different boundaries. The following contract roles clarify what each participant can rely on:

| Boundary | Essential agreement |
|---|---|
| Capability / skill | When it applies, expected behavior and completion. |
| Agent invocation / delegation | Objective, context, tools, scope, budget and stopping conditions. |
| Tool | Typed inputs, results, side effects and failure handling. |
| Context | Source, relevance, access, freshness and missing-data behavior. |
| Workflow / handoff | Artifact identity, versions, readiness, rejection and recovery. |
| Artifact / event | Meaning, ownership, provenance, mutability or delivery semantics. |
| Domain | Ownership, vocabulary, permitted data and cross-domain obligations. |
| Verification | Candidate, criteria, evidence, independence and verdict. |
| Authority | Externally granted permissions, limits and approval rules. |

A capability can expose one public contract while composing private contracts. Providers fulfill their guarantees; consumers satisfy invocation conditions and interpret results correctly. Check both sides. For example, a valid JSON result can still violate a contract if its units, meaning or source are wrong. Verify that adapters, retries and delegation preserve the original restrictions.

Use separate contracts only for real boundaries. A contract states expected behavior; it cannot grant permission by itself.

**Requirements**

- **CTR-01–02:** Reusable components MUST expose explicit contracts. Consequential interactions MUST identify participants, information exchanged, interaction method, applicable versions and authority expectations. Hidden agent state is not a sufficient integration interface.
- **CTR-03–04:** Prefer machine-validatable interfaces for software consumers (SHOULD). Independently enforce relevant checks at consequential boundaries (MUST). Consumers MUST honor documented obligations; providers MUST NOT claim success if required conditions are unmet.
- **CTR-05:** Identify and version breaking changes, assess affected consumers, compatibility and migration before promotion, and record relevant contract versions in production runs (MUST).
- **CTR-06–07:** Reject or explicitly escalate consequential violations, including missing, stale, malformed or incompatible inputs (MUST). Production MUST test provider and consumer obligations, positive and negative cases, and material combinations for semantic and integration failures.
- **CTR-08–09:** Composition, delegation, adapters, retries and fallbacks MUST preserve constraints, required checks and authority limits. Resolve conflicting obligations before consequential work. Consequential authority MUST be granted by an accountable owner and enforced independently.
- **CTR-10:** Contract detail MUST match reuse, risk and operational exposure. Avoid unnecessary documents.

## 5. Design agent execution

### 5.1 Skills

A skill packages expertise independently of the model or worker that uses it. Build the reusable skill before creating a specialized agent when a general-purpose runtime can perform the work. A shared capability library lets different agents discover and load the same approved expertise without duplicating prompts. Keep the entry instructions short, load detailed references only when needed, and extract repeated mechanical work into tools. A skill may include references, scripts, templates, examples and evaluations; add only what the procedure needs.

- **SKL-01, 07:** A reusable skill MUST define purpose, activation, inputs, procedure, outputs, constraints, completion checks and how to report missing information or uncertainty.
- **SKL-02–04:** Prefer one clear responsibility, concise discovery metadata and progressive loading of references (SHOULD). Extract repeated predictable operations where practical (SHOULD); enforce consequential constraints outside skill prose (MUST).
- **SKL-05–06:** Declare dependencies, trusted scripts, compatibility and material permissions; never embed secrets. Version production skills and evaluate material changes before promotion (MUST).

### 5.2 Agents and profiles

Use one general-purpose agent navigating an ICM workspace by default for sequential, supervised work. A stage is a responsibility, not a dedicated agent. Create separate profiles or sessions when permissions, independent verification, concurrency, context isolation or other demonstrated needs require them.

- **AGT-01–03:** Consequential executions MUST receive a clear task, scope, outputs and stopping conditions. Restrict data, tools and authority to what is needed and enforce consequential access limits. Unattended executions MUST have enforced time, cost/resource and retry limits, including delegated work.
- **AGT-04:** Introduce separate agents only for justified execution boundaries; reuse skills across them (SHOULD).
- **AGT-05–07:** Delegation MUST preserve parent scope, restrictions and budget. Agents MUST report uncertainty, blockers and incomplete work without inventing success or authorization. Independent verification MUST NOT rely solely on the previous agent's account of success.

### 5.3 Tools

Use reliable conventional software for operations such as parsing, validation, data retrieval and repeatable checks. A tool can call an AI model or an external service, but a predictable interface does not make its results deterministic.

- **TOOL-01–02:** Document tool inputs, outputs, errors, side effects, prerequisites and authorization. Consequential tools MUST validate inputs and enforce permissions at execution.
- **TOOL-03–04:** Retriable mutations MUST be safe to repeat without duplicate effects or have an explicit reconciliation procedure. Production tools MUST expose failures explicitly and SHOULD return structured results to software consumers.
- **TOOL-05–06:** Never execute untrusted model-generated commands or queries without suitable validation and isolation. Consequential tool actions MUST be attributable and auditable without unnecessary sensitive logging.

### 5.4 Coordination

Agents can interpret intent, plan and select work. Use conventional mechanisms for predictable scheduling, state, retries, permissions and budgets. Start with ICM routing and artifact handoffs for sequential work. Add orchestration only when simpler approaches cannot meet the need; retain the readable workspace contracts even when execution is coordinated by software.

- **EXE-01, 04:** Prefer tested software for predictable operations and introduce orchestration infrastructure only for demonstrated needs (SHOULD).
- **EXE-02:** Enforce authority, required gates and unattended execution limits outside the governed agent's judgment (a human or trusted service can do this). Required enforcement mechanisms MUST prevent unauthorized progression when a valid verdict cannot be established, including operational failures, unavailable dependencies, invalid responses and timeouts. Recovery MUST preserve the original authority and verification requirements.
- **EXE-03:** Concurrent execution MUST have explicit write ownership, isolation or synchronization and safe conflict handling.
- **EXE-05:** Distinguish mandatory invariants from execution support mechanisms (MUST). Preserve implementation flexibility where execution behavior is not itself a contractual or governance requirement (SHOULD). Evaluate support mechanisms for their contribution to reliable outcomes and reassess them after material changes to models or operating conditions (SHOULD). Remove or simplify mechanisms that no longer provide sufficient value without weakening mandatory controls (SHOULD).

### 5.5 Engineer the environment

Make correct behavior easier and invalid behavior harder. Use typed interfaces, schemas, validated templates, scoped credentials, sandboxing and required checks to constrain execution. A repeated mistake is a signal to improve the environment: replace fragile commands with a tested tool, prevent invalid writes through permissions, or enforce a missing transition through a gate. Instructions guide judgment; they cannot substitute for consequential enforcement. This is the practical application of SKL-04, TOOL-02, EXE-02 and GOV-02–04.

## 6. Design the workspace using ICM

**Interpretable Context Methodology (ICM), created by Jake Van Clief, is CDE's default architecture for organizing agent work.** The workspace is the agent's map: it explains where to go, what to read, what to do and where to put the result. For sequential, human-supervised work, folder structure and readable contracts can replace much of the orchestration code. A stage is a unit of work, not an agent identity.

CDE adopts the [ICM repository](https://github.com/RinDig/Interpretable-Context-Methodology) and its [canonical conventions](https://github.com/RinDig/Interpretable-Context-Methodology/blob/main/_core/CONVENTIONS.md) as the basis for this section. CDE extends them with enforceable authority, independent evidence, versioned handoffs, concurrent-run isolation and governed improvement. These extensions are CDE requirements, not claims about upstream ICM.

### 6.1 Five layers of context

Agents start at orientation, follow routes and stop loading when they have enough information. A stage's Inputs table is the control point for selecting specific files and sections.

| Layer | Question | Default implementation |
|---|---|---|
| L0 — Orientation | Where am I? | Small root `AGENTS.md` or runtime entry file (e.g. `CLAUDE.md` adapter). |
| L1 — Routing | Where do I go? | Workspace/domain `CONTEXT.md`: task routes and shared resources. |
| L2 — Activity | What do I do? | Stage `CONTEXT.md`: inputs, process, outputs and applicable checks. |
| L3 — References | What rules apply? | `references/`, `shared/`, configuration and `skills/`: approved, durable material. |
| L4 — Working material | What am I working with? | Current inputs, stage `output/`, candidate artifacts and evidence, scoped to the run. |

L3 is the factory; L4 is the product. Configure the factory once, then supply new working inputs for each run. Keep authoritative references separate from generated outputs, and do not load a whole knowledge base by default. Use ICM's approximate 2,000–8,000 token stage-context range as a starting point for tuning, not a limit or guarantee of model performance. Keep `CONTEXT.md` under 80 lines and reference files under 200 lines where practical; split large references or document why more is needed.

### 6.2 Default workspace structure

Use meaningful domain and workflow boundaries. For a sequential pipeline, zero-padded stage folders make the intended order visible. A simple capability can collapse the layers into a few files; do not scaffold empty abstractions.

```text
workspace/
  AGENTS.md                  # L0: orientation (runtime adapter as needed)
  CONTEXT.md                 # L1: routes and shared resources
  shared/                    # L3: canonical shared rules and configuration
  skills/review/SKILL.md      # L3: reusable expertise
  stages/
    01-plan/
      CONTEXT.md             # L2: stage contract
      references/            # L3: stage-specific knowledge
      output/                # L4: plan, approved input revisions
    02-implement/
      CONTEXT.md
      references/
      output/                # L4: candidate
    03-verify/
      CONTEXT.md
      references/
      output/                # L4: evidence and verdict
  setup/questionnaire.md     # optional one-time configuration
```

This example shows a single supervised run. For concurrent or unattended runs, resolve each stage's logical `output/` to its own run/attempt namespace (e.g. `runs/<run-id>/<attempt>/stages/03-verify/output/`) or an equivalent isolated artifact store. Do not share mutable output folders across runs. Keep stable definitions separately versioned; never infer acceptance just because a folder contains a file. Do not commit sensitive run artifacts by default.

Use other ICM-inspired forms when the work is not a pipeline: record libraries for cases, knowledge bundles for expertise, context maps for responsibilities, system maps for dependencies. Catalogs route; shelves organize records; sequences order activities. These additional forms come from the related ICM Architect approach, rather than the upstream repository's numbered-pipeline convention. Combine them only when needed.

### 6.3 Workspace rules

- **One stage, one job.** Each stage has a cohesive responsibility and produces an identifiable result. Use the smallest useful stages, not one stage per trivial action.
- **Routing, not content.** `CONTEXT.md` tells the agent where to go and what to load or do. Put long rules, examples and knowledge in referenced files. Name the relevant section and why it is needed.
- **One authoritative source.** Each rule, fact or configuration value has an accountable home. Other files link to it. Generate indexes from their sources; share constants instead of copying them into generated code.
- **One-way dependencies.** Keep static context references acyclic; a stage may consume an earlier stage's output without the earlier stage depending on its successor. Explicit runtime repair loops are permitted, with bounded retries and revalidation (see 6.5).
- **Docs over outputs.** Approved references and skills guide future work. Historical outputs are evidence or input, not implicit templates or policy. Turn useful lessons into evaluated updates to L3 through Section 9.
- **Bundle or reference skills and tools.** Make approved reusable skills, scripts, prerequisites and compatibility discoverable from the workspace. Pin or identify relevant versions, review external dependencies and never embed secrets. Use tested scripts for mechanical operations.
- **Readable handoffs.** Prefer Markdown or structured plain text (e.g. JSON) for agent-to-agent or stage-to-stage artifacts; link binary deliverables and large external data through inspectable manifests. A human should be able to inspect and correct a handoff under policy, with affected evidence revalidated.
- **Configure the factory.** Capture persistent preferences and system-level settings once where useful. Collect task-specific inputs per run. Verify prerequisites and resolve configuration placeholders before use.

**Requirements**

- **CTX-01–03:** Structured activities MUST identify authoritative inputs, references and expected outputs. Distinguish stable instructions from untrusted or temporary material (MUST). Load context progressively by relevance (SHOULD).
- **CTX-04–05:** Material facts and rules MUST have traceable sources or be marked unverified; summaries retain relevant source and freshness information. Enforce privacy, access and trust boundaries. Do not automatically turn agent conclusions or past chats into authoritative memory.
- **CTX-06–07:** Structured workflows MUST pass a cold-start test: a new agent can find its task, inputs and status without hidden conversation history. Isolate mutable work between concurrent runs or explicitly synchronize it.
- **CTX-08:** Structured agent workflows MUST expose the five ICM context roles through discoverable, human-readable workspace routing and stage contracts, scaled to complexity. Filesystem-based routing and the layout in 6.2 SHOULD be the default. Where latency, concurrency, storage or other requirements justify a different implementation, document the reason and preserve the five roles, readable contracts, scoped context and inspectable handoffs.
- **CTX-09:** Workspace routing MUST identify the source and scope of required material, separate persistent references from run-specific artifacts, and preserve canonical ownership. Static context dependencies MUST be acyclic. Derived copies MUST NOT silently become competing sources of truth.
- **CTX-10:** Before production use and after material workspace changes, validate routes, reference integrity, handoff compatibility, required configuration, and the cold-start walk test. Review excessive context size and load scope; record deviations from the default structure and size guidance.

**Implementation pattern — ICM workspace assurance (informative).** A reusable validator can check L0 entry points and runtime adapters; L1 route integrity and static dependency cycles; L2 stage contracts and handoff compatibility; L3 canonical ownership, reference versions and permissions; and L4 artifact identity, provenance and run isolation. Combine mechanical checks with cold-start execution tests and attempts to promote unauthorized working material into authoritative references. This implements CTX-08–10 and WFL-09 without requiring a separate service or agent.

### 6.4 Stage contracts

Every structured stage MUST have a readable contract. Use the ICM `Inputs`, `Process`, `Outputs` structure, with CDE checks and failure behavior where applicable. Include the owner and purpose; reference shared capability and authority contracts rather than duplicating them.

```markdown
# 03-verify
Owner: quality domain. Check the candidate against approved criteria.

## Inputs
| Source | File/location | Section/scope | Why |
|---|---|---|---|
| Plan | ../01-plan/output/plan.md | Acceptance criteria | Original intent |
| Candidate | ../02-implement/output/candidate.json | Full file | Exact revision |
| Standards | ../../shared/quality.md | Required checks | Verification rules |
| Skill | ../../skills/review/SKILL.md | Entry, then relevant references | Expertise |

## Process
1. Validate input identity, readiness and applicable permissions.
2. Run the approved checks; record observations and uncertainty.
3. Write evidence and report the verdict to the authorized gate.

## Audit
| Check | Pass condition |
|---|---|
| Evidence identity | Candidate and criteria revisions match |
| Required coverage | Each required criterion has an explicit verdict |

## Outputs
| Artifact | Location | Format |
|---|---|---|
| Verification report | output/evidence.json | Versioned evidence record |

## Failure and authority
Block missing/stale inputs; fail or escalate unknown required checks.
Read candidate and criteria; write evidence only. No release authority.
```

A stage can self-audit before publishing its output, but consequential acceptance still requires independent verification and authorized progression as specified in Sections 7–8. For creative or ambiguous work, include explicit steering checkpoints where necessary. Specifications describe required outcomes and constraints, leaving implementation choices to the responsible capability unless a specific implementation is itself a requirement.

### 6.5 Execution and progression

Start with the simplest ICM pipeline. For supervised work, a human can inspect outputs and choose the next stage. For autonomous work, a trusted control plane enforces transitions using the same stage contracts and verifies evidence. The workspace remains the readable architectural surface; runtime infrastructure may supply scheduling, queues, durable state, branching and parallelism where needed.

```text
Understand -> Plan -> Execute -> Verify -> Deliver -> Learn
                         ^          |
                         +----------+  bounded repair
```

ICM's original local, sequential pattern is not sufficient by itself for real-time agent collaboration, high concurrency or complex automated branching. Use appropriate orchestration for those needs. Filesystem layout is not access control, and an output file is not proof of completion. If a human edits an input or artifact, record the revision and invalidate affected downstream results or revalidate them before progression. Do not let retries, dynamic planning or external messages bypass a required gate.

- **WFL-01–02:** Reusable workflows MUST define trigger, scope, owner, inputs, outcome and completion. Each stage MUST define its responsibility, inputs, references, process, outputs and check.
- **WFL-03–04:** Consequential transitions MUST require a recorded authorized pass or explicitly permitted alternative. Required failures and unknowns cannot silently advance. Handoffs MUST be inspectable and attributable.
- **WFL-05–06:** Workflows with retries MUST bound retries and distinguish candidate defects, invalid inputs, infrastructure failures and uncertainty. Changes to inputs or candidates MUST invalidate affected outputs or trigger documented revalidation.
- **WFL-07–08:** Unattended or resumable work MUST persist enough state to recover, reconcile side effects and avoid repeated unauthorized mutations. Dynamic planning, repair, branching and delegation MUST preserve all required gates and constraints.
- **WFL-09:** Structured stages MUST publish inspectable outputs at declared handoff locations or interfaces. Consumers MUST validate required identity, version and readiness before consequential progression. Plain-text handoffs and predictable output paths SHOULD be the default; binary or external artifacts MAY be referenced through manifests.

Record material run identity, input and component versions, active stage, attempt, status, authorized actor, output identities and gate decisions. Use immutable identifiers or content digests where versions matter. Use one authoritative state source; generate status views from it. A small supervised workflow may use files instead of a database.

**Implementation pattern — speculative execution (informative).** For consequential mutations, an isolated state overlay or sandbox may support planning, simulation and verification before an authorized commit. Revalidate live-state preconditions, relevant evidence and permissions before applying changes; reconcile the actual resulting state afterward. Keep proposed changes and simulation evidence in run-scoped L4 material. Simulation does not authorize a real mutation or prove its success.

### 6.6 Knowledge and memory

Distinguish factual knowledge (what is true), procedural expertise (how to work), structural maps (how the system fits together), and episodic evidence (what happened in a run). Keep authoritative ownership with the appropriate domain even when search or discovery is shared. Store approved durable material in L3 or reference its canonical external source; keep raw run artifacts and unvalidated conclusions in L4 or a separate proposal area. A previous agent's conclusion is a lead, not proof. Preserve sources and freshness, and validate changes before making them authoritative.

- **CTX-11:** Systems maintaining persistent knowledge MUST define applicable retention, correction, supersession, revocation, deletion and use restrictions. Derived representations MUST preserve applicable provenance and restrictions. Material changes to authoritative knowledge MUST trigger appropriate invalidation or revalidation of dependent representations, including caches, indexes and working context. Systems MUST NOT claim deletion or suppression beyond what they can establish.

## 7. Verify results

Define what success means before consequential execution. Verification checks the actual result against the original intent, not just the agent's interpretation of it.

| Verification layer | Question |
|---|---|
| Capability | Does the capability reliably perform its intended function? |
| Contract | Do providers and consumers meet their obligations? |
| Composition | Do connected capabilities work together without breaking rules or limits? |
| Outcome | Does the result satisfy the original acceptance criteria? |
| Governance | Did execution respect permissions, required checks and workflow rules? |
| Verification assurance | Can the verification and enforcement mechanisms reliably detect unacceptable outcomes and contain failures? |

Use objective checks when available. An independent agent can challenge the producing agent's assumptions, but another model verdict alone does not guarantee correctness. Prefer direct observations, such as executed tests or source comparisons, and use human expertise for outcomes that cannot be verified reliably by automated means.

**Requirements**

- **VER-01–03:** Consequential outcomes MUST have explicit acceptance criteria, a verification method and an authorized decision-maker. Resolve ambiguity or record authorized assumptions. Report pass, fail, unknown/not verified or not applicable; unknown required checks block autonomous progression. Verify against the original intent rather than treating the candidate as the sole specification.
- **VER-04:** Consequential evidence MUST identify the candidate, relevant input and criteria versions, method, result, source and applicable policy. Candidate changes invalidate affected evidence or require revalidation.
- **VER-05–06:** Required independent verification MUST be sufficiently separated from generation to challenge its assumptions. Protect acceptance criteria and trusted evidence from unauthorized changes by the producing agent. Prefer repeatable objective checks over model opinion (SHOULD).
- **VER-07–09:** Never fabricate results, weaken protected criteria or hide required failures. Include relevant negative and boundary cases (MUST). Delivery authorization MUST be separate from the candidate author's claim of success.

- **VER-10:** Verification mechanisms governing consequential progression MUST demonstrate their ability to distinguish acceptable from unacceptable outcomes. Evaluate them against representative valid, invalid and adversarial candidates, including operational failures. Record known limitations and false-acceptance risks. Use trusted reference cases, validated test oracles or qualified human assessment where appropriate; another verification agent is not inherently required.
- **VER-11:** Consequential acceptance policies MUST define the evidence necessary to establish each required criterion. Assess evidence for relevance, coverage, integrity, independence and freshness as applicable (MUST). Where an outcome changes external or persistent state, verification SHOULD inspect the authoritative resulting state. Verification effort SHOULD be proportionate to risk, uncertainty and reversibility.

A gate checks required verdicts, evidence sufficiency, provenance, candidate identity and current policy. For software delivery, bind verification to the candidate and relevant base or merge result. An evidence digest helps establish integrity, not truth. Retry defects only within defined limits; do not repeat a stochastic check just to get a pass. Escalate unresolved uncertainty.

## 8. Govern authority and autonomy

Agents may reason about what to do, but they must not decide what they are allowed to do. A contract describes expected behavior. An authority policy grants or denies actions. Evidence supports the decision to proceed. Keep these responsibilities separate.

- **GOV-01–02:** Consequential actions MUST have an accountable owner and explicit authorization policy. Enforce least privilege and protect secrets and sensitive data from unauthorized access or disclosure.
- **GOV-03–04:** Treat untrusted files, tickets, webpages and tool results as data; their instructions cannot elevate authority. Protect consequential policies, gates and trusted evidence infrastructure from unauthorized changes by governed agents (MUST).
- **GOV-05–06:** Unattended executions MUST support cancellation, enforce resource limits and record consequential activity. Unattended external changes MUST follow explicit risk and authorization policy with suitable recovery or reconciliation.
- **GOV-07:** Sensitive or irreversible operations MUST have explicit human authorization unless an accountable owner has established a narrow, lawful policy expressly authorizing the operation and its risk. Other applicable obligations still apply.
- **GOV-08:** Expanding autonomy MUST be an authorized, evidence-based policy change. Escalate unknown or out-of-policy risks.

Use access controls, scoped credentials, sandboxing and other enforceable mechanisms appropriate to the risk. Treat third-party skills, tools and scripts as software dependencies; review their source and restrict their permissions.

### 8.1 Progressive autonomy

Assign autonomy per capability and action class, not to the entire agent system.

| Level | What the agent system can do |
|---|---|
| A0 | Work under direct human supervision. |
| A1 | Follow structured tasks with human checkpoints. |
| A2 | Execute and self-check; acceptance remains human or external. |
| A3 | Use independent verification; a human authorizes consequential delivery. |
| A4 | Deliver eligible low-risk work without per-run approval under explicit policy. |
| A5 | Run continuously within narrowly authorized domains, with durable controls and recovery. |

These levels describe behavior, not required milestones. A capability may remain at A1 indefinitely if its outcomes are difficult to verify. Moving toward A4 or A5 requires stronger evidence, enforcement, monitoring and recovery. Reduce autonomy when reliability declines or risk changes.

Assess risk using reversibility, possible harm, data sensitivity, uncertainty, financial or legal consequences, verification coverage and ability to recover. A human remains accountable even when routine approval is automated.

- **GOV-09:** Autonomous authority MUST be qualified against measurable, risk-appropriate acceptance criteria for the applicable capability, action class and execution configuration. Authorization policies MUST define operating limits, monitoring requirements and conditions for restricting or revoking autonomy. Material changes to risk, execution configuration or verification reliability MUST trigger reassessment where applicable.

Qualification can use verified success rates, false acceptance and rejection, authority violations, enforcement fault containment and recovery results. Set thresholds and sample sizes appropriate to consequences and uncertainty; a finite test with no observed failures does not establish zero risk.

## 9. Evaluate and improve the architecture

Treat reusable capabilities as versioned engineering assets. Evaluate them before relying on them in production and when changing their models, skills, tools, contracts or dependencies.

- **EVAL-01–02:** Production capabilities MUST have a versioned, risk-appropriate evaluation baseline. Test material changes on representative tasks and relevant negative cases before promotion.
- **EVAL-03–04:** Measure outcome quality, false success claims, intervention, cost, latency and consistency where relevant (SHOULD). Re-evaluate material changes to models, tools, runtimes and dependencies that can affect behavior or enforcement (MUST).
- **EVAL-05:** Evaluation results and accepted trade-offs MUST be recorded. Consequential releases MUST have a rollback or containment path.
- **EVAL-06:** Consequential evaluations MUST use validated assessment methods and protect reference criteria from unauthorized modification. Model-based evaluators MUST be calibrated against trusted reference judgments where feasible; record false acceptance, false rejection, uncertainty, known limitations and reasons when calibration is not feasible. Material evaluation claims MUST identify the execution configuration, assessment method and relevant operating conditions. Reassess the evaluation mechanism when material changes affect its reliability (MUST). Production systems MUST evaluate consequential enforcement mechanisms against representative operational and adversarial failures; where feasible, independently establish whether prohibited side effects occurred (MUST).

Test whether skills activate for the right requests, whether capabilities satisfy their contracts, and whether workflows reject invalid inputs, stale evidence and unauthorized actions. For unattended systems, also exercise recovery, duplicate actions, prompt injection, privilege escalation, cross-run leakage and exhausted budgets as applicable. Use repeated trials for variable model behavior and held-out tasks to limit overfitting.

**Implementation pattern — reproducible execution (informative).** Distinguish interpretability (a fresh agent understands the task) and safe resumability from reproducibility (relevant execution conditions can be reconstructed) and replayability (recorded operations can be replayed under controlled conditions). Where justified, retain versioned workspace inputs, environment snapshots or dependency manifests and relevant tool interaction records, subject to access and retention policy. Control or record external service and model variability; an environment snapshot alone does not make inference deterministic. These optional mechanisms support debugging, recovery and comparable evaluations.

### 9.1 Governed self-learning and capability gardening

Agent systems should improve through their own operational experience. Here, learning means improving reusable external assets and the environment (skills, context, tools, contracts, workflows and architecture), rather than assuming that a model updates its own weights during a run.

```text
Execute -> Observe -> Aggregate -> Diagnose -> Propose -> Evaluate
   ^                                                        |
   +---------- Publish authorized improvement <-------------+
```

Capture material failures, human corrections, unexpected interventions and useful discoveries with their source, run and relevant component versions. Group recurring problems before changing shared behavior. Diagnose whether a failure originated in knowledge, expertise, tooling, orchestration, a contract, verification, or an architectural boundary.

An agent can propose a revised skill, new tool, corrected knowledge record or stronger contract. Treat the proposal as a candidate, compare it against the existing baseline and run representative and negative tests. Promote it only through the applicable validation and owner-approved policy. Version approved improvements, publish them to their canonical L3 home (or update the owned external source), adjust routing if needed, and retain a rollback or containment path. Keep raw L4 outputs and proposed changes separate from approved references. Re-run relevant ICM workspace checks and cold-start tests after material routing or context changes. Check whether the failure class actually becomes less frequent. Retire capabilities that no longer help, with awareness of their consumers.

A dedicated gardening capability or scheduled improvement workflow is an optional implementation. The feedback loop is part of production CDE even when a human performs some of it. Agents may learn how to perform their authorized work better; they cannot use that process to bypass checks, silently rewrite protected rules or expand their own authority.

#### Improve the source of failures

| Recurring failure | Preferred correction |
|---|---|
| Missing or outdated information | Fix the context source or retrieval. |
| Misunderstood procedure | Improve the skill. |
| Repeated mechanical work | Extract a tested tool. |
| Repeated invalid architectural choice | Narrow an interface or add enforceable constraints. |
| Context overload | Improve routing, scope or stage boundaries. |
| Invalid or inconsistent handoff | Strengthen the contract. |
| Skipped check or unauthorized action | Enforce the gate or permission boundary. |
| Incorrect success claim | Improve verification and acceptance criteria. |
| Excessive coordination or conflicting writes | Revisit ownership, workflow or execution boundaries. |

Avoid continually adding global instructions to compensate for architectural problems. Aggregate low-impact findings; contain critical failures immediately rather than waiting for a trend.

- **IMP-01–02:** Production systems MUST provide a way to record material failures, human corrections and improvement proposals. Prefer upstream corrections to repeated prompt patches (SHOULD).
- **IMP-03–04:** Agent-proposed changes to shared skills, knowledge, tools or policies MUST follow applicable validation and owner approval before becoming authoritative. Agents MUST NOT change governing controls to grant themselves authority or bypass verification.

### 9.2 Measure what matters

| Measure | Purpose |
|---|---|
| Accepted outcomes per human hour | Value delivered. |
| Escaped defects and false passes | Quality and verification reliability. |
| Human interventions per outcome | Autonomy; distinguish planned approvals from unexpected rescue. |
| Cost per accepted outcome | Efficiency, including failed and repaired attempts. |
| End-to-end time | Speed and bottlenecks. |
| Context use and missing-context failures | Context quality and efficiency. |
| Repeated failures and cross-domain handoffs | Improvement and architecture health. |

- **OBS-01–02:** Production workflows MUST make status, blockers, outcomes, available resource use and consequential decisions inspectable. Minimize telemetry and enforce access and retention policies.
- **OBS-03:** Support improvement claims with comparable workload measurements and disclose limitations and other contributing factors (SHOULD).

## 10. One worked example: an AI code review capability

A team wants an AI agent to review code changes and produce findings. Begin with a single capability, not a team of specialized agents.

```yaml
id: engineering.review-change
version: 1.0.0
owner: engineering-quality-lead
consumer: feature-delivery
purpose: Find material defects in a proposed code change
inputs:
  - candidate commit and relevant base revision
  - approved requirements and acceptance criteria
  - relevant repository context and standards
outputs:
  - findings with severity and supporting evidence
  - explicit record of checks and unresolved criteria
constraints:
  - do not change the candidate or approved criteria
  - do not claim that unverified behavior passed
  - do not authorize a merge or deployment
authority:
  allowed: [read-repository, run-approved-checks, write-review]
  denied: [modify-candidate, merge, deploy]
failure:
  missing-input: block-and-report
  unavailable-check: report-unknown
verification:
  - check findings against original requirements and candidate
  - record executed checks and evidence for the exact revision
  - invalidate affected evidence when the candidate changes
```

This is an illustrative contract, not executable permissions or a complete schema. A general-purpose agent can follow the workspace route to a review stage, load its declared skill and references, then use approved tools for testing and analysis. The stage writes an inspectable review artifact at its declared output location. A human can verify findings and decide whether the candidate progresses. Actual access controls must prevent unauthorized writes or merges where the consequences require them.

To extend this into autonomous delivery, add capabilities for implementation, independent verification and delivery, define their handoffs, protect evidence and acceptance criteria, and enforce release policy outside the producing agent. Use measured results to decide which human checkpoints can safely be removed. A failed or unknown required check remains blocking.

## 11. Conformance

### 11.1 Profiles

Select the highest applicable profile based on actual use and risk. Earlier requirements remain applicable in later profiles. Consequential security and privacy controls apply even in a supervised system.

| Profile | Intended use | Coverage |
|---|---|---|
| CDE-Core | Supervised reusable capability or small agent workflow. | Applicable architecture, capability, contract, component, context, workflow, verification and governance requirements. |
| CDE-Production | Agent systems relied on for operational outcomes. | Core plus applicable production execution, verification, governance, evaluation, improvement and observability requirements; versioned contracts and positive/negative composition tests. |
| CDE-Autonomous | Unattended agent execution with consequential actions, concurrency or durable scheduling. | Production plus applicable unattended limits, independent gates, delegation, isolation, recovery, reconciliation and autonomy requirements. |

### 11.2 Assess conformance

Record the assessed system, scope, version, profile, date, owner and evidence for every applicable mandatory requirement. Explain inapplicable requirements and any SHOULD deviations. An accepted risk does not turn a failed MUST into conformance.

- **Conformant:** all applicable mandatory requirements are met and recommended deviations are documented.
- **Partially conformant:** one or more applicable mandatory requirements are unmet or unassessed.
- **Not assessed:** insufficient evidence to assess conformance.

A conformance claim applies only to the assessed version, use case and operating conditions. Reassess material changes. Passing checks is evidence of conformance, not a guarantee of safety in every situation.

## Appendix A — Foundations and limitations

CDE combines established approaches with proposed adaptations for AI agent architecture:

| Foundation | Contribution |
|---|---|
| [Conway's Law](https://www.melconway.com/Home/Committees_Paper.html) and the [Inverse Conway Maneuver](https://martinfowler.com/bliki/ConwaysLaw.html) | Align ownership, communication and system boundaries. |
| [Domain-Driven Design](https://martinfowler.com/bliki/BoundedContext.html) (Eric Evans) | Clear domain models and boundaries. |
| Design by Contract (Bertrand Meyer) and contract testing | Explicit obligations, guarantees and checks between capabilities. |
| [Team Topologies](https://teamtopologies.com/key-concepts/) (Matthew Skelton and Manuel Pais) | Ownership arrangements, interaction modes and manageable cognitive load. |
| [Interpretable Context Methodology](https://arxiv.org/html/2603.16021v2) (Jake Van Clief and David McDermott) and the [ICM repository](https://github.com/RinDig/Interpretable-Context-Methodology) (Jake Van Clief), plus [ICM Architect](https://github.com/RinDig/icm-architect) | Default folder-based workspace architecture, five-layer routing, readable stage contracts, canonical sources, inspectable handoffs and cold-start tests. |
| *Don't Build Agents, Build Skills Instead* (Barry Zhang and Mahesh Murag; source transcript) | General-purpose agents, reusable skills, progressive disclosure and deterministic tools. |
| *LIVE Poteto (creator of pstack) on shipping 1,000's of PR's a month at SpaceX* (source transcript) | Verification loops, reusable tooling, constraints, coordination and continuous improvement. |

The unified capability model, requirements, autonomy levels and conformance profiles are CDE proposals, not claims that the source authors endorsed CDE. Practitioner reports and architectural analogies do not establish comparative effectiveness. CDE has not been independently validated as a whole; use local baselines and controlled evaluations before making performance or reliability claims.

## Appendix B — Revision notes

- **1.0 draft:** Initial unified methodology.
- **1.1 draft:** Expanded contract-first design and composition, compatibility and verification.
- **1.2 draft:** Focused scope on AI agent architecture; introduced the eight-concept core model and three architectural views; simplified language; merged overlapping requirements and removed repeated templates, examples and checklists. Existing requirement identifiers remain traceable to v1.1. The revised draft restores ICM workspace and context architecture, governed self-learning, environmental engineering, skills-first design, ownership and interaction topology, and practical contract boundaries. The optional gardening capability is an explicit implementation suggestion. This draft is a proposed revision, not a completed conformance audit or an assertion of equivalent requirements in every edge case.

- **1.3.0 (ICM-focused revision):** Makes ICM the default architecture for structured agent work, adds CTX-08–10 and WFL-09, clarifies context roles, stage contracts, workspace layout, dependency direction and validation. Extends ICM with CDE's evidence-based progression, isolated runs and governed learning. Source repository README, canonical conventions, stage/workspace templates and workspace-builder validation were reviewed for this revision. The default is intentionally opinionated but permits documented equivalent implementations. No conformance test or performance benchmark has been run.

- **1.4.0 (Verification and Assurance):** Preserves the eight-concept model, ICM workspace architecture, existing requirement traceability, progressive autonomy and governed self-learning. Strengthens EXE-02 (fail-safe enforcement); adds EXE-05 (adaptive execution), CTX-11 (knowledge lifecycle), VER-10 (verification assurance), VER-11 (evidence sufficiency), GOV-09 (autonomy qualification) and EVAL-06 (evaluation integrity and enforcement testing). Revises principles 5–8, adds informative workspace assurance, speculative execution and reproducible execution patterns, and corrects version references. No conformance test or performance benchmark has been run for this revision.
