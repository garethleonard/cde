# Distribution design and verification record

2026-12-14 · Gareth · CDE 1.4.0 · CDE-Core · supervised distribution tooling and reusable skill

The owner confirmed **Capability-Driven Engineering** and authorized the unchanged local 1.4.0 source. [Founding manifest](releases/1.4.0/manifest.json) identifies the bytes and all 98 IDs. This review covers the local implementation and its controls. Hosted rollout, independent acceptance, and operational or autonomous use remain unassessed. No full conformance claim.

## Decisions and trace

| Requirements | Decision and evidence | Remaining boundary |
|---|---|---|
| ARCH-01–07, CAP-01–03 | Gareth controls release decisions. [Routes](CONTEXT.md) separate authorship, validation, publication and consumption. Git provides versioned storage. Python handles deterministic checks. | Review new complexity against observed failures. No employer dependencies or background services. |
| CTR-01–10, TOOL-01–06 | [CLI](scripts/cde.py) emits verified JSON for consumers and fails nonzero on errors. [Schema v1](schemas/manifest.schema.json) describes the stable wire format. Rebuilding sorted, indented JSON with final LF enforces exact fields, dates, paths and IDs. | SHA-256 detects content drift. A compromised publisher could replace bytes and digest together. Trust approved Git access, protected reviews and independently recorded hashes. |
| SKL-01–07, AGT-01–07 | [Skill v1](skills/cde/SKILL.md) resolves and records evidence. Configure renders the invocation path only. No agent delegation or unattended agent execution. | Clients may decline tools or omit skill selection. Verify each account with a real task before reliance. |
| EXE-01–05, WFL-01–09 | Single-writer locks, versioned paths, atomic local pointer replacement, one fetch with a 60-second subprocess limit, bounded CI jobs. A pin remains readable across updates. [Stages](CONTEXT.md) define owner handoffs. | Promotion spans multiple files. A verified Git commit is the publication unit. See [recovery](README.md#future-releases). No automatic retries or autonomous scheduling. |
| CTX-01–11 | [Orientation](AGENTS.md), routing and stage table, approved references, isolated drafts and temporary tests fulfill five roles. A compact table replaces separate stage folders for a single CLI. Release archives are durable. Cache copies are disposable after dependent runs finish. | A local cache cannot prove a publisher is current offline. Stop use of withdrawn pins. Purge restricted copies under owner policy. Git history and third-party copies need separate remediation. |
| VER-01–11, GOV-01–09 | [Test suite](tests/test_cde.py), base-tree comparison, explicit reviewed hash and human review before merge. CI verification runs read-only. Optional archive creation has a separate write job. | An actor with direct write access can bypass local gates. Human review must check semantics, authority and unchanged criteria. Missing verification blocks reliance. No authority to promote autonomously. |
| EVAL-01–06, IMP-01–04, OBS-01–03 | Production evaluation and telemetry are outside this local Core assessment. Preserve test failures, corrections and proposed improvements in private review records scoped to the commit. Re-run checks on material changes. | Before operational rollout evaluate real accounts, outages, recovery and access controls. No reliability or performance claims. |

## Acceptance baseline

Run `python3 -m unittest discover -s tests -v` against the candidate commit. All cases must pass. The suite uses temporary Git publishers and caches. It exercises promotion, invalid headers and IDs, draft exclusion, release continuity, archive deletion and mutation, offline availability, corruption, stale rollback, source switching, concurrent writer refusal, symlink conflicts, skill preservation, the founding checksum, independent expected ID ranges and local routing. Also run `python3 scripts/cde.py validate --base BASE_SHA` against the trusted prior commit. Record the actual commit, results, runtime and outstanding checks with each review. A second human should compare candidate intent, changed obligations and negative cases independently.

The ID parser targets the founding Markdown convention. It does not reason about prose, renumbered meanings or hidden changes to applicability. Git fetch requires a trusted source and downloads a shallow snapshot including committed history files in the current tree. It executes no fetched scripts. Use trusted local Git configuration, restrict access to cache and project directories and review workflow dependencies before enabling writes. Hosted Actions, connector freshness, private credentials and actual model behavior require live acceptance.

## Read-only extension boundary

A future MCP adapter can return the validated current manifest, list verified release identities and read an exact version plus digest. Resolve only known immutable paths, reuse existing validation, expose provenance and freshness, and return explicit errors on unknown or conflicting versions. Keep release authority, credentials and arbitrary filesystem paths outside that interface. No server is included.
