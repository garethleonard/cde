# Routes and stage contracts

Gareth owns each decision. Work in a dedicated checkout per release and a distinct temporary directory per test run. Git commits and the reviewed change request are the durable handoff. Start a new review when inputs change.

| Task | Inputs and references | Action | Output and acceptance |
|---|---|---|---|
| Prepare | Owner request, current [standard](CDE.md), [manifest](manifest.json) | Edit one ignored file in drafts. Assess changed obligations, consumers and migration | Local candidate and review record including exact SHA-256. Wait for owner approval |
| Promote | Approved digest, candidate, [CLI](scripts/cde.py), [schema](schemas/manifest.schema.json) | Follow [release procedure](README.md#future-releases) | New archive, matching root pair and changelog. Require validation against base and [tests](tests/test_cde.py) |
| Publish | Reviewed diff and passing checks | Owner merges to protected main. Optional [archive job](.github/workflows/release.yml) | Inspect main and fresh pin against reviewed digest. Stop distribution on conflict |
| Consume | Trusted source and [skill](skills/cde/SKILL.md) or [chat block](integrations/CHAT.md) | Resolve once, inspect pinned requirements and evaluate evidence | Task-local trace and gaps. No automatic state promotion |
| Change tooling | [Review baseline](REVIEW.md), affected [guides](README.md#clients) | Test with temporary Git sources, review trust boundaries and compatibility | Changed code, test evidence and owner decision before rollout |

Persistent references belong here. Keep conversations, private evidence and credentials outside the repository. Do not use a previous task's pin for a fresh execution.
