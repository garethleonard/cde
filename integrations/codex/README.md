# Codex

Use the [project skill](https://developers.openai.com/codex/skills) under `.agents/skills/cde/SKILL.md`. In the distribution checkout run both commands with your authorized project path.

```sh
python3 scripts/cde.py configure codex --project "$PROJECT"
python3 scripts/cde.py health codex --project "$PROJECT"
```

In a fresh project session invoke `$cde` and request the pin evidence. Compare its digest with health output. Sandboxed or cloud sessions need their own accessible installation and authorized source access.
