# Claude Code

Use the [project skill](https://code.claude.com/docs/en/skills) under `.claude/skills/cde/SKILL.md`. In the distribution checkout run both commands with your own authorized project path.

```sh
python3 scripts/cde.py configure claude-code --project "$PROJECT"
python3 scripts/cde.py health claude-code --project "$PROJECT"
```

Open a fresh project session. Invoke `/cde` and request the pin evidence. Check the reported digest against the health output. Allow access to the trusted checkout, selected cache and Git source only where authorized.
