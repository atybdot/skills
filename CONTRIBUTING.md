# Contributing

This repo holds agent skills. Each skill is a directory under `skills/` with a `SKILL.md` and whatever references and scripts it needs.

## Before you push

```bash
./scripts/validate.sh
claude plugin validate .
```

`validate.sh` checks that every `SKILL.md` opens with frontmatter, that the `name` matches its directory and follows the slug rules, that the description is long enough to be useful, that every file a skill points at exists, that the Claude plugin and marketplace manifests agree, and that JSON, Python and shell files parse.

If you changed anything under `skills/`, bump `version` in `.claude-plugin/plugin.json` in the same commit. Claude plugin users only receive an update when that number changes; without a bump the plugin reports "already at the latest version" and ships nothing. CI fails a pull request that skips it.

CI runs the same checks on every push and pull request, then confirms `npx skills add . --list` still discovers the skill.

## Writing a skill

- Put the trigger in the description. An agent only reads the body after the description matches the request, so name the words a real person would use, including the ones that are not industry jargon.
- Write steps with a finish condition. "Done when X exists" is testable. "Do a good job" is not.
- Keep evidence and scores apart. Store raw material so a later rescoring does not force a new collection run.
- Test the scripts on a small sample before opening the pull request. A skill that tells an agent to run a broken command is worse than no skill.
- Do not add a dependency a user has to install. Python standard library and `curl` are enough.

## Pull requests

One skill per pull request. Say what the skill does, who it is for, and how you tested it. If it changes scoring or counting rules, say which numbers move and why.

## Style

Sentence case headings. Plain words. No em dashes. Short paragraphs. State facts and numbers rather than adjectives.
