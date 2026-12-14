# Capability-Driven Engineering

[Current standard](CDE.md) · [Manifest](manifest.json) · [Release history](CHANGELOG.md) · [Design and evidence](REVIEW.md)

Gareth approved distribution of the exact 1.4.0 file on 2026-12-14. The document retains its original “Proposed standard” label. Distribution approval is recorded separately. Only this founding digest may carry that label. The [archive](releases/1.4.0/CDE.md) is byte-identical to the supplied file.

**Publish once by merging an approved release into main.** Each new skill execution reads main at one Git commit, verifies the release and returns an immutable path. Configured chats request the current manifest at use time. No background service, account-wide updates or guarantee of hosted retrieval. Local installation requires Python 3.9+, Git 2.28+ and a trusted POSIX checkout. Commands below run from its root.

## Initial publishing

1. Check `git status --short` is empty. Run the checks below. Review all tracked files and confirm distribution rights before choosing visibility. Public visibility enables anonymous direct links. For restricted use, keep it private and grant read access only to authorized accounts.
2. Create an empty personal GitHub repository named **cde**, without starter files. Replace OWNER. Run these commands yourself when ready to publish.

```sh
python3 scripts/cde.py validate --base HEAD
python3 -m unittest discover -s tests -v
git remote add origin git@github.com:OWNER/cde.git
git push -u origin main
python3 scripts/cde.py install --source git@github.com:OWNER/cde.git --replace-source
python3 scripts/cde.py pin
```

3. Protect main before further changes. Disable force pushes and deletion, require pull requests, the **distribution** check and approval by a trusted human reviewer. Dismiss stale approvals and restrict bypass. Review changes to validators, tests and workflows independently. Reserve tag creation for maintainers. Configure [cde-release environment protections](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments) for main and required reviewers where available. If plan or reviewer limits prevent enforcement, keep release authority manual and restrict write access. An environment name alone provides no approval.
4. Optionally run **Publish approved archive** in Actions on main with the reviewed version and digest to create a GitHub Release and tag. It does not promote drafts. The distribution pointer is already live when main changes. Compare a fresh pin with the reviewed digest before enabling clients.

## Local installation

Keep the tooling checkout at a stable path. This installation initially uses its local main branch. On another machine clone the trusted repository first, then use one source per cache.

```sh
python3 scripts/cde.py install --source "$PWD"
# Or, for a fresh account after publication
python3 scripts/cde.py --home "$HOME/.standards/cde-personal" install --source https://github.com/OWNER/cde.git
python3 scripts/cde.py sync
python3 scripts/cde.py version
python3 scripts/cde.py verify
python3 scripts/cde.py pin
python3 scripts/cde.py pin --offline
```

The default cache is `~/.standards/cde/`. Repeat the same `--home PATH` **before** each command for a separate installation. Use separate OS users or isolated runtimes for independent credentials. Use a credential manager or SSH agent. Do not put tokens in URLs. Explicit `install --replace-source --source URL` rebinds an existing cache after verification. Without it a different source fails. Repeating install with the same source refreshes safely.

`version` and `verify` validate local bytes only. `sync` and `pin` fetch the current committed main, check both canonical and archived pairs, refuse rollbacks and conflicting versions, and return JSON with the verified path. A failed fetch exits nonzero. Explicit offline pins always disclose unknown freshness. Retain old directories for in-flight executions. For corruption, quarantine the cache, reinstall from a trusted source and compare against the last approved digest before resuming. Remove a stale lock directory only after confirming its writer stopped and inspecting any partial output.

## Clients

| Client | One-time setup per authorized scope |
|---|---|
| [Claude Chat](integrations/claude/README.md) | Profile or project instructions and web fetch or GitHub |
| [ChatGPT](integrations/chatgpt/README.md) | Custom Instructions and GitHub app or public links |
| [Grok Chat](integrations/grok/README.md) | Custom instructions and web search |
| [Claude Code](integrations/claude-code/README.md) | Project .claude skill |
| [Codex](integrations/codex/README.md) | Project .agents skill |
| [Grok Build](integrations/grok-build/README.md) | Same local .agents skill |

For chats copy the [permanent instructions and acceptance test](integrations/CHAT.md). For coding clients set `PROJECT` to an existing authorized personal project and follow its guide. Configuration creates only a missing skill directory and file. Identical content is a no-op. Conflicts and symlinks fail closed. Keep machine-specific generated paths out of shared commits. If the project requires CDE on every task, append “Invoke the cde skill before architecture, implementation or review and report its pin or blocker” to its applicable instructions after preserving them. Otherwise invoke explicitly. Discovery alone cannot ensure invocation.

`health` exercises sync and checks the exact configured file. Confirm actual invocation in the client. Standard releases require no skill edits. For tool or skill changes review the checkout update, preserve any old skill outside discovery paths, rerun configure and health, and retest. Never configure an employer workspace without its owner's permission.

## Future releases

1. Create a branch from current main. Copy CDE.md to `drafts/next.md`. Edit only that ignored candidate. Use UTF-8, a new increasing stable `**Version:** X.Y.Z` header and `**Status:** Approved` only when ready for approval. Retain existing ID meanings and declarations such as `- **ARCH-01–03:** text`. Ranges and comma groups count as individual IDs. Preserve retired IDs with traceable dispositions. Document breaking changes, impact, migration and deviations.
2. Have the accountable human review the exact candidate, previous diff, test evidence and applicability. Record the decision, approver and digest from `shasum -a 256 drafts/next.md` in the review record. Do not compute an approval argument automatically. Changed bytes require fresh approval.
3. Substitute the approved values below. The release command changes local files only.

```sh
python3 scripts/cde.py release drafts/next.md X.Y.Z --approver "NAME" --approve-sha256 REVIEWED_DIGEST
python3 scripts/cde.py validate --base HEAD
python3 -m unittest discover -s tests -v
git add CDE.md manifest.json CHANGELOG.md releases
git diff --cached --stat
git commit -m "Approve CDE X.Y.Z"
```

4. Review the full diff and submit the branch for protected review. After merge, check the live pin and optionally publish the matching GitHub archive. Never edit an old release. For an error suspend use, communicate the affected digest and publish a corrected higher version through the same gates. Reassess in-flight work. Offline readers cannot receive automatic revocation.

The CLI checks digest binding, syntax and continuity. Approver names are attestations, not authenticated signatures. Protected review and control of the trusted source are essential. If interrupted during promotion, do not commit partial output. Preserve evidence, start from the last verified commit in a clean checkout, recheck the candidate digest and repeat the gate.
