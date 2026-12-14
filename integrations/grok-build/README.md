# Grok Build

Use [local project skills](https://grok.com/help/customization/skills). Grok Build and Codex share `.agents/skills/cde/SKILL.md` in the same project. From the distribution checkout run both commands with an authorized project path.

```sh
python3 scripts/cde.py configure grok-build --project "$PROJECT"
python3 scripts/cde.py health grok-build --project "$PROJECT"
```

Invoke `/cde` in a fresh local session and compare its pin with health output. A local skill and its absolute paths do not provision a cloud agent. Configure each isolated runtime separately if supported.
